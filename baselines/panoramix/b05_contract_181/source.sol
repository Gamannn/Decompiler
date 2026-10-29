# Palkeoramix decompiler. 

def storage:
  stor0 is address at storage 0
  prizeFund is uint256 at storage 1
  lastInvestorAddress is address at storage 2
  lastInvestedAt is uint256 at storage 3
  totalInvestors is uint256 at storage 4
  totalInvested is uint256 at storage 5
  invested is mapping of uint256 at storage 6
  atBlock is mapping of uint256 at storage 7
  referrers is mapping of address at storage 8

def totalInvestors(): # not payable
  return totalInvestors

def lastInvestedAt(): # not payable
  return lastInvestedAt

def referrers(address _param1): # not payable
  return referrers[_param1]

def totalInvested(): # not payable
  return totalInvested

def invested(address _param1): # not payable
  return invested[_param1]

def atBlock(address _param1): # not payable
  return atBlock[_param1]

def lastInvestor(): # not payable
  return lastInvestorAddress

def prizeFund(): # not payable
  return prizeFund

#
#  Regular functions
#

def _fallback(?) payable: # default function
  if not call.value:
      prizeFund += 7 * call.value / 100
      call stor0 with:
         value call.value / 10 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      if not invested[caller]:
          totalInvestors++
          if lastInvestorAddress != caller:
              if call.value > 0:
                  if not invested[caller]:
                      if calldata.size == 20:
                          mem[128 len calldata.size] = call.data[0 len calldata.size]
                          require mem[128 len 20] != caller
                          if invested[mem[128 len 20]] > 0:
                              referrers[caller] = mem[128 len 20]
                  if referrers[caller]:
                      call referrers[caller] with:
                         value call.value / 10 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                  lastInvestorAddress = caller
                  lastInvestedAt = block.number
              atBlock[caller] = block.number
              invested[caller] += call.value
              totalInvested += call.value
          else:
              if block.number < lastInvestedAt + 42:
                  if call.value > 0:
                      if not invested[caller]:
                          if calldata.size == 20:
                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                              require mem[128 len 20] != caller
                              if invested[mem[128 len 20]] > 0:
                                  referrers[caller] = mem[128 len 20]
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                  atBlock[caller] = block.number
                  invested[caller] += call.value
                  totalInvested += call.value
              else:
                  prizeFund = 0
                  if call.value > 0:
                      if not invested[caller]:
                          if calldata.size == 20:
                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                              require mem[128 len 20] != caller
                              if invested[mem[128 len 20]] > 0:
                                  referrers[caller] = mem[128 len 20]
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                  atBlock[caller] = block.number
                  invested[caller] += call.value
                  totalInvested += call.value
                  if prizeFund > 0:
                      call caller with:
                         value prizeFund wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
          stop
      if not referrers[caller]:
          if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > (9 * eth.balance(this.address)) - (9 * prizeFund) / 10:
              if lastInvestorAddress != caller:
                  if call.value <= 0:
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                          call caller with:
                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  if invested[caller]:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                          call caller with:
                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  if 20 != calldata.size:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                          call caller with:
                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                  require mem[128 len 20] != caller
                  if invested[mem[128 len 20]] <= 0:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                          call caller with:
                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  referrers[caller] = mem[128 len 20]
                  if not referrers[caller]:
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                          call caller with:
                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  call referrers[caller] with:
                     value call.value / 10 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  lastInvestorAddress = caller
                  lastInvestedAt = block.number
                  atBlock[caller] = block.number
                  invested[caller] += call.value
                  totalInvested += call.value
                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                      stop
                  call caller with:
                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
              else:
                  if block.number < lastInvestedAt + 42:
                      if call.value <= 0:
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                              call caller with:
                                 value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      if invested[caller]:
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                              call caller with:
                                 value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      if 20 != calldata.size:
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                              call caller with:
                                 value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      mem[128 len calldata.size] = call.data[0 len calldata.size]
                      require mem[128 len 20] != caller
                      if invested[mem[128 len 20]] <= 0:
                          if not referrers[caller]:
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                  call caller with:
                                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                              stop
                          call caller with:
                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      else:
                          referrers[caller] = mem[128 len 20]
                          if not referrers[caller]:
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                  call caller with:
                                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                              stop
                          call caller with:
                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                               gas 2300 * is_zero(value) wei
                  else:
                      prizeFund = 0
                      if call.value <= 0:
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                              call caller with:
                                 value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      if invested[caller]:
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                              call caller with:
                                 value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      if 20 != calldata.size:
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                              call caller with:
                                 value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      mem[128 len calldata.size] = call.data[0 len calldata.size]
                      require mem[128 len 20] != caller
                      if invested[mem[128 len 20]] > 0:
                          referrers[caller] = mem[128 len 20]
                          if not referrers[caller]:
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund <= 0:
                                  stop
                              call caller with:
                                 value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          else:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                      else:
                          if not referrers[caller]:
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                  call caller with:
                                     value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund <= 0:
                              stop
                          call caller with:
                             value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                               gas 2300 * is_zero(value) wei
          else:
              if lastInvestorAddress != caller:
                  if call.value > 0:
                      if not invested[caller]:
                          if calldata.size == 20:
                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                              require mem[128 len 20] != caller
                              if invested[mem[128 len 20]] > 0:
                                  referrers[caller] = mem[128 len 20]
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                  atBlock[caller] = block.number
                  invested[caller] += call.value
                  totalInvested += call.value
                  if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                      call caller with:
                         value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                  stop
              if block.number < lastInvestedAt + 42:
                  if call.value <= 0:
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                          call caller with:
                             value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  if invested[caller]:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                          call caller with:
                             value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  if 20 != calldata.size:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                          call caller with:
                             value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                  require mem[128 len 20] != caller
                  if invested[mem[128 len 20]] <= 0:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                          call caller with:
                             value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  referrers[caller] = mem[128 len 20]
                  if not referrers[caller]:
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                          call caller with:
                             value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  call referrers[caller] with:
                     value call.value / 10 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  lastInvestorAddress = caller
                  lastInvestedAt = block.number
                  atBlock[caller] = block.number
                  invested[caller] += call.value
                  totalInvested += call.value
                  if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 <= 0:
                      stop
                  call caller with:
                     value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
              else:
                  prizeFund = 0
                  if call.value <= 0:
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund > 0:
                          call caller with:
                             value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  if invested[caller]:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund > 0:
                          call caller with:
                             value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  if 20 != calldata.size:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund > 0:
                          call caller with:
                             value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                  require mem[128 len 20] != caller
                  if invested[mem[128 len 20]] <= 0:
                      if not referrers[caller]:
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund > 0:
                              call caller with:
                                 value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      call referrers[caller] with:
                         value call.value / 10 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund <= 0:
                          stop
                      call caller with:
                         value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                  else:
                      referrers[caller] = mem[128 len 20]
                      if not referrers[caller]:
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund > 0:
                              call caller with:
                                 value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      call referrers[caller] with:
                         value call.value / 10 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund <= 0:
                          stop
                      call caller with:
                         value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                           gas 2300 * is_zero(value) wei
      else:
          if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > (9 * eth.balance(this.address)) - (9 * prizeFund) / 10:
              if lastInvestorAddress != caller:
                  if call.value <= 0:
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                          call caller with:
                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  if invested[caller]:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                          call caller with:
                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  if 20 != calldata.size:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                          call caller with:
                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                  require mem[128 len 20] != caller
                  if invested[mem[128 len 20]] <= 0:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                          call caller with:
                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  referrers[caller] = mem[128 len 20]
                  if not referrers[caller]:
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                          call caller with:
                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  call referrers[caller] with:
                     value call.value / 10 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  lastInvestorAddress = caller
                  lastInvestedAt = block.number
                  atBlock[caller] = block.number
                  invested[caller] += call.value
                  totalInvested += call.value
                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                      stop
                  call caller with:
                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
              else:
                  if block.number < lastInvestedAt + 42:
                      if call.value <= 0:
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                              call caller with:
                                 value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      if invested[caller]:
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                              call caller with:
                                 value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      if 20 != calldata.size:
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                              call caller with:
                                 value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      mem[128 len calldata.size] = call.data[0 len calldata.size]
                      require mem[128 len 20] != caller
                      if invested[mem[128 len 20]] <= 0:
                          if not referrers[caller]:
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                  call caller with:
                                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                              stop
                          call caller with:
                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      else:
                          referrers[caller] = mem[128 len 20]
                          if not referrers[caller]:
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                  call caller with:
                                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                              stop
                          call caller with:
                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                               gas 2300 * is_zero(value) wei
                  else:
                      prizeFund = 0
                      if call.value <= 0:
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                              call caller with:
                                 value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      if invested[caller]:
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                              call caller with:
                                 value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      if 20 != calldata.size:
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                              call caller with:
                                 value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      mem[128 len calldata.size] = call.data[0 len calldata.size]
                      require mem[128 len 20] != caller
                      if invested[mem[128 len 20]] > 0:
                          referrers[caller] = mem[128 len 20]
                          if not referrers[caller]:
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund <= 0:
                                  stop
                              call caller with:
                                 value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          else:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                      else:
                          if not referrers[caller]:
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                  call caller with:
                                     value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund <= 0:
                              stop
                          call caller with:
                             value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                               gas 2300 * is_zero(value) wei
          else:
              if lastInvestorAddress != caller:
                  if call.value > 0:
                      if not invested[caller]:
                          if calldata.size == 20:
                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                              require mem[128 len 20] != caller
                              if invested[mem[128 len 20]] > 0:
                                  referrers[caller] = mem[128 len 20]
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                  atBlock[caller] = block.number
                  invested[caller] += call.value
                  totalInvested += call.value
                  if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                      call caller with:
                         value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                  stop
              if block.number < lastInvestedAt + 42:
                  if call.value <= 0:
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                          call caller with:
                             value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  if invested[caller]:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                          call caller with:
                             value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  if 20 != calldata.size:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                          call caller with:
                             value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                  require mem[128 len 20] != caller
                  if invested[mem[128 len 20]] <= 0:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                          call caller with:
                             value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  referrers[caller] = mem[128 len 20]
                  if not referrers[caller]:
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                          call caller with:
                             value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  call referrers[caller] with:
                     value call.value / 10 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  lastInvestorAddress = caller
                  lastInvestedAt = block.number
                  atBlock[caller] = block.number
                  invested[caller] += call.value
                  totalInvested += call.value
                  if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 <= 0:
                      stop
                  call caller with:
                     value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
              else:
                  prizeFund = 0
                  if call.value <= 0:
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund > 0:
                          call caller with:
                             value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  if invested[caller]:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund > 0:
                          call caller with:
                             value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  if 20 != calldata.size:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund > 0:
                          call caller with:
                             value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                  require mem[128 len 20] != caller
                  if invested[mem[128 len 20]] <= 0:
                      if not referrers[caller]:
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund > 0:
                              call caller with:
                                 value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      call referrers[caller] with:
                         value call.value / 10 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund <= 0:
                          stop
                      call caller with:
                         value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                  else:
                      referrers[caller] = mem[128 len 20]
                      if not referrers[caller]:
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund > 0:
                              call caller with:
                                 value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      call referrers[caller] with:
                         value call.value / 10 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund <= 0:
                          stop
                      call caller with:
                         value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                           gas 2300 * is_zero(value) wei
  else:
      if 10^16 == call.value:
          prizeFund += 7 * call.value / 100
          call stor0 with:
             value call.value / 10 wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          if not invested[caller]:
              totalInvestors++
              if lastInvestorAddress != caller:
                  if call.value > 0:
                      if not invested[caller]:
                          if calldata.size == 20:
                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                              require mem[128 len 20] != caller
                              if invested[mem[128 len 20]] > 0:
                                  referrers[caller] = mem[128 len 20]
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                  atBlock[caller] = block.number
                  invested[caller] += call.value
                  totalInvested += call.value
              else:
                  if block.number < lastInvestedAt + 42:
                      if call.value > 0:
                          if not invested[caller]:
                              if calldata.size == 20:
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] > 0:
                                      referrers[caller] = mem[128 len 20]
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                  else:
                      prizeFund = 0
                      if call.value > 0:
                          if not invested[caller]:
                              if calldata.size == 20:
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] > 0:
                                      referrers[caller] = mem[128 len 20]
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if prizeFund > 0:
                          call caller with:
                             value prizeFund wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
              stop
          if not referrers[caller]:
              if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > (9 * eth.balance(this.address)) - (9 * prizeFund) / 10:
                  if lastInvestorAddress != caller:
                      if call.value <= 0:
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                              call caller with:
                                 value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      if invested[caller]:
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                              call caller with:
                                 value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      if 20 != calldata.size:
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                              call caller with:
                                 value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      mem[128 len calldata.size] = call.data[0 len calldata.size]
                      require mem[128 len 20] != caller
                      if invested[mem[128 len 20]] <= 0:
                          if not referrers[caller]:
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                  call caller with:
                                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                              stop
                          call caller with:
                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      else:
                          referrers[caller] = mem[128 len 20]
                          if not referrers[caller]:
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                  call caller with:
                                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                              stop
                          call caller with:
                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                               gas 2300 * is_zero(value) wei
                  else:
                      if block.number < lastInvestedAt + 42:
                          if call.value <= 0:
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                  call caller with:
                                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          if invested[caller]:
                              if referrers[caller]:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                  call caller with:
                                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          if 20 != calldata.size:
                              if referrers[caller]:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                  call caller with:
                                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          mem[128 len calldata.size] = call.data[0 len calldata.size]
                          require mem[128 len 20] != caller
                          if invested[mem[128 len 20]] > 0:
                              referrers[caller] = mem[128 len 20]
                              if not referrers[caller]:
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                                      stop
                                  call caller with:
                                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              else:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                          else:
                              if not referrers[caller]:
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                                  stop
                              call caller with:
                                 value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                   gas 2300 * is_zero(value) wei
                      else:
                          prizeFund = 0
                          if call.value <= 0:
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                  call caller with:
                                     value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          if invested[caller]:
                              if referrers[caller]:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                  call caller with:
                                     value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          if 20 != calldata.size:
                              if referrers[caller]:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                  call caller with:
                                     value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          mem[128 len calldata.size] = call.data[0 len calldata.size]
                          require mem[128 len 20] != caller
                          if invested[mem[128 len 20]] <= 0:
                              if not referrers[caller]:
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund <= 0:
                                      stop
                                  call caller with:
                                     value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              else:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                          else:
                              referrers[caller] = mem[128 len 20]
                              if referrers[caller]:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                              else:
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund <= 0:
                                      stop
                                  call caller with:
                                     value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
              else:
                  if lastInvestorAddress != caller:
                      if call.value <= 0:
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                              call caller with:
                                 value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      if invested[caller]:
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                              call caller with:
                                 value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      if 20 != calldata.size:
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                              call caller with:
                                 value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      mem[128 len calldata.size] = call.data[0 len calldata.size]
                      require mem[128 len 20] != caller
                      if invested[mem[128 len 20]] <= 0:
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                              call caller with:
                                 value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      referrers[caller] = mem[128 len 20]
                      if not referrers[caller]:
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                              call caller with:
                                 value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      call referrers[caller] with:
                         value call.value / 10 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 <= 0:
                          stop
                      call caller with:
                         value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                  else:
                      if block.number < lastInvestedAt + 42:
                          if call.value <= 0:
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                  call caller with:
                                     value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          if invested[caller]:
                              if referrers[caller]:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                  call caller with:
                                     value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          if 20 != calldata.size:
                              if referrers[caller]:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                  call caller with:
                                     value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          mem[128 len calldata.size] = call.data[0 len calldata.size]
                          require mem[128 len 20] != caller
                          if invested[mem[128 len 20]] <= 0:
                              if not referrers[caller]:
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                      call caller with:
                                         value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 <= 0:
                                  stop
                              call caller with:
                                 value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          else:
                              referrers[caller] = mem[128 len 20]
                              if not referrers[caller]:
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                      call caller with:
                                         value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 <= 0:
                                  stop
                              call caller with:
                                 value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                      else:
                          prizeFund = 0
                          if call.value <= 0:
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                  call caller with:
                                     value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          if invested[caller]:
                              if referrers[caller]:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                  call caller with:
                                     value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          if 20 != calldata.size:
                              if referrers[caller]:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                  call caller with:
                                     value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          mem[128 len calldata.size] = call.data[0 len calldata.size]
                          require mem[128 len 20] != caller
                          if invested[mem[128 len 20]] > 0:
                              referrers[caller] = mem[128 len 20]
                              if not referrers[caller]:
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund <= 0:
                                      stop
                                  call caller with:
                                     value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              else:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                          else:
                              if not referrers[caller]:
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                      call caller with:
                                         value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund <= 0:
                                  stop
                              call caller with:
                                 value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                                   gas 2300 * is_zero(value) wei
          else:
              if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > (9 * eth.balance(this.address)) - (9 * prizeFund) / 10:
                  if lastInvestorAddress != caller:
                      if call.value <= 0:
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                              call caller with:
                                 value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      if invested[caller]:
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                              call caller with:
                                 value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      if 20 != calldata.size:
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                              call caller with:
                                 value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      mem[128 len calldata.size] = call.data[0 len calldata.size]
                      require mem[128 len 20] != caller
                      if invested[mem[128 len 20]] <= 0:
                          if not referrers[caller]:
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                  call caller with:
                                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                              stop
                          call caller with:
                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      else:
                          referrers[caller] = mem[128 len 20]
                          if not referrers[caller]:
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                  call caller with:
                                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                              stop
                          call caller with:
                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                               gas 2300 * is_zero(value) wei
                  else:
                      if block.number < lastInvestedAt + 42:
                          if call.value <= 0:
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                  call caller with:
                                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          if invested[caller]:
                              if referrers[caller]:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                  call caller with:
                                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          if 20 != calldata.size:
                              if referrers[caller]:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                  call caller with:
                                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          mem[128 len calldata.size] = call.data[0 len calldata.size]
                          require mem[128 len 20] != caller
                          if invested[mem[128 len 20]] > 0:
                              referrers[caller] = mem[128 len 20]
                              if not referrers[caller]:
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                                      stop
                                  call caller with:
                                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              else:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                          else:
                              if not referrers[caller]:
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                                  stop
                              call caller with:
                                 value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                   gas 2300 * is_zero(value) wei
                      else:
                          prizeFund = 0
                          if call.value <= 0:
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                  call caller with:
                                     value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          if invested[caller]:
                              if referrers[caller]:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                  call caller with:
                                     value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          if 20 != calldata.size:
                              if referrers[caller]:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                  call caller with:
                                     value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          mem[128 len calldata.size] = call.data[0 len calldata.size]
                          require mem[128 len 20] != caller
                          if invested[mem[128 len 20]] <= 0:
                              if not referrers[caller]:
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund <= 0:
                                      stop
                                  call caller with:
                                     value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              else:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                          else:
                              referrers[caller] = mem[128 len 20]
                              if referrers[caller]:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                              else:
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund <= 0:
                                      stop
                                  call caller with:
                                     value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
              else:
                  if lastInvestorAddress != caller:
                      if call.value <= 0:
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                              call caller with:
                                 value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      if invested[caller]:
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                              call caller with:
                                 value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      if 20 != calldata.size:
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                              call caller with:
                                 value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      mem[128 len calldata.size] = call.data[0 len calldata.size]
                      require mem[128 len 20] != caller
                      if invested[mem[128 len 20]] <= 0:
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                              call caller with:
                                 value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      referrers[caller] = mem[128 len 20]
                      if not referrers[caller]:
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                              call caller with:
                                 value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      call referrers[caller] with:
                         value call.value / 10 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 <= 0:
                          stop
                      call caller with:
                         value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                  else:
                      if block.number < lastInvestedAt + 42:
                          if call.value <= 0:
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                  call caller with:
                                     value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          if invested[caller]:
                              if referrers[caller]:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                  call caller with:
                                     value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          if 20 != calldata.size:
                              if referrers[caller]:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                  call caller with:
                                     value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          mem[128 len calldata.size] = call.data[0 len calldata.size]
                          require mem[128 len 20] != caller
                          if invested[mem[128 len 20]] <= 0:
                              if not referrers[caller]:
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                      call caller with:
                                         value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 <= 0:
                                  stop
                              call caller with:
                                 value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          else:
                              referrers[caller] = mem[128 len 20]
                              if not referrers[caller]:
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                      call caller with:
                                         value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 <= 0:
                                  stop
                              call caller with:
                                 value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                   gas 2300 * is_zero(value) wei
                      else:
                          prizeFund = 0
                          if call.value <= 0:
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                  call caller with:
                                     value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          if invested[caller]:
                              if referrers[caller]:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                  call caller with:
                                     value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          if 20 != calldata.size:
                              if referrers[caller]:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                  call caller with:
                                     value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              stop
                          mem[128 len calldata.size] = call.data[0 len calldata.size]
                          require mem[128 len 20] != caller
                          if invested[mem[128 len 20]] > 0:
                              referrers[caller] = mem[128 len 20]
                              if not referrers[caller]:
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund <= 0:
                                      stop
                                  call caller with:
                                     value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              else:
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                          else:
                              if not referrers[caller]:
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                      call caller with:
                                         value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              lastInvestorAddress = caller
                              lastInvestedAt = block.number
                              atBlock[caller] = block.number
                              invested[caller] += call.value
                              totalInvested += call.value
                              if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund <= 0:
                                  stop
                              call caller with:
                                 value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                                   gas 2300 * is_zero(value) wei
      else:
          if 10^17 == call.value:
              prizeFund += 7 * call.value / 100
              call stor0 with:
                 value call.value / 10 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              if invested[caller]:
                  if not referrers[caller]:
                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > (9 * eth.balance(this.address)) - (9 * prizeFund) / 10:
                          if lastInvestorAddress != caller:
                              if call.value <= 0:
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              if invested[caller]:
                                  if referrers[caller]:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              if 20 != calldata.size:
                                  if referrers[caller]:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                              require mem[128 len 20] != caller
                              if invested[mem[128 len 20]] > 0:
                                  referrers[caller] = mem[128 len 20]
                                  if not referrers[caller]:
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                                          stop
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  else:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                              else:
                                  if not referrers[caller]:
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                                      stop
                                  call caller with:
                                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                       gas 2300 * is_zero(value) wei
                          else:
                              if block.number < lastInvestedAt + 42:
                                  if call.value <= 0:
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if invested[caller]:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if 20 != calldata.size:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] <= 0:
                                      if not referrers[caller]:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                                              stop
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      else:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                  else:
                                      referrers[caller] = mem[128 len 20]
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                      else:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                                              stop
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  prizeFund = 0
                                  if call.value <= 0:
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                          call caller with:
                                             value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if invested[caller]:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                          call caller with:
                                             value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if 20 != calldata.size:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                          call caller with:
                                             value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] > 0:
                                      referrers[caller] = mem[128 len 20]
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      else:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                  else:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                      else:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund <= 0:
                                              stop
                                          call caller with:
                                             value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                      else:
                          if lastInvestorAddress != caller:
                              if call.value <= 0:
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                      call caller with:
                                         value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              if invested[caller]:
                                  if referrers[caller]:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                      call caller with:
                                         value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              if 20 != calldata.size:
                                  if referrers[caller]:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                      call caller with:
                                         value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                              require mem[128 len 20] != caller
                              if invested[mem[128 len 20]] <= 0:
                                  if not referrers[caller]:
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                          call caller with:
                                             value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 <= 0:
                                      stop
                                  call caller with:
                                     value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              else:
                                  referrers[caller] = mem[128 len 20]
                                  if not referrers[caller]:
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                          call caller with:
                                             value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 <= 0:
                                      stop
                                  call caller with:
                                     value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                          else:
                              if block.number < lastInvestedAt + 42:
                                  if call.value <= 0:
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                          call caller with:
                                             value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if invested[caller]:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                          call caller with:
                                             value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if 20 != calldata.size:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                          call caller with:
                                             value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] > 0:
                                      referrers[caller] = mem[128 len 20]
                                      if not referrers[caller]:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 <= 0:
                                              stop
                                          call caller with:
                                             value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      else:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                  else:
                                      if not referrers[caller]:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                              call caller with:
                                                 value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                          stop
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 <= 0:
                                          stop
                                      call caller with:
                                         value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                              else:
                                  prizeFund = 0
                                  if call.value <= 0:
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                          call caller with:
                                             value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if invested[caller]:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                          call caller with:
                                             value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if 20 != calldata.size:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                          call caller with:
                                             value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] <= 0:
                                      if not referrers[caller]:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund <= 0:
                                              stop
                                          call caller with:
                                             value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      else:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                  else:
                                      referrers[caller] = mem[128 len 20]
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                      else:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund <= 0:
                                              stop
                                          call caller with:
                                             value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                  else:
                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > (9 * eth.balance(this.address)) - (9 * prizeFund) / 10:
                          if lastInvestorAddress != caller:
                              if call.value <= 0:
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              if invested[caller]:
                                  if referrers[caller]:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              if 20 != calldata.size:
                                  if referrers[caller]:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                              require mem[128 len 20] != caller
                              if invested[mem[128 len 20]] > 0:
                                  referrers[caller] = mem[128 len 20]
                                  if not referrers[caller]:
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                                          stop
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  else:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                              else:
                                  if not referrers[caller]:
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                                      stop
                                  call caller with:
                                     value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                       gas 2300 * is_zero(value) wei
                          else:
                              if block.number < lastInvestedAt + 42:
                                  if call.value <= 0:
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if invested[caller]:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if 20 != calldata.size:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] <= 0:
                                      if not referrers[caller]:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                                              stop
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      else:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                  else:
                                      referrers[caller] = mem[128 len 20]
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                      else:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                                              stop
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  prizeFund = 0
                                  if call.value <= 0:
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                          call caller with:
                                             value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if invested[caller]:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                          call caller with:
                                             value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if 20 != calldata.size:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                          call caller with:
                                             value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] > 0:
                                      referrers[caller] = mem[128 len 20]
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      else:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                  else:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                      else:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund <= 0:
                                              stop
                                          call caller with:
                                             value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                      else:
                          if lastInvestorAddress != caller:
                              if call.value <= 0:
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                      call caller with:
                                         value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              if invested[caller]:
                                  if referrers[caller]:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                      call caller with:
                                         value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              if 20 != calldata.size:
                                  if referrers[caller]:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                      call caller with:
                                         value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                              require mem[128 len 20] != caller
                              if invested[mem[128 len 20]] <= 0:
                                  if not referrers[caller]:
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                          call caller with:
                                             value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 <= 0:
                                      stop
                                  call caller with:
                                     value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                              else:
                                  referrers[caller] = mem[128 len 20]
                                  if not referrers[caller]:
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                          call caller with:
                                             value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 <= 0:
                                      stop
                                  call caller with:
                                     value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                          else:
                              if block.number < lastInvestedAt + 42:
                                  if call.value <= 0:
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                          call caller with:
                                             value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if invested[caller]:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                          call caller with:
                                             value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if 20 != calldata.size:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                          call caller with:
                                             value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] > 0:
                                      referrers[caller] = mem[128 len 20]
                                      if not referrers[caller]:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 <= 0:
                                              stop
                                          call caller with:
                                             value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      else:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                  else:
                                      if not referrers[caller]:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                              call caller with:
                                                 value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                          stop
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 <= 0:
                                          stop
                                      call caller with:
                                         value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                              else:
                                  prizeFund = 0
                                  if call.value <= 0:
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                          call caller with:
                                             value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if invested[caller]:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                          call caller with:
                                             value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if 20 != calldata.size:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                          call caller with:
                                             value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] <= 0:
                                      if not referrers[caller]:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund <= 0:
                                              stop
                                          call caller with:
                                             value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      else:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                  else:
                                      referrers[caller] = mem[128 len 20]
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                      else:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund <= 0:
                                              stop
                                          call caller with:
                                             value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
              else:
                  totalInvestors++
                  if lastInvestorAddress != caller:
                      if call.value > 0:
                          if not invested[caller]:
                              if calldata.size == 20:
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] > 0:
                                      referrers[caller] = mem[128 len 20]
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      stop
                  if block.number < lastInvestedAt + 42:
                      if call.value > 0:
                          if not invested[caller]:
                              if calldata.size == 20:
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] > 0:
                                      referrers[caller] = mem[128 len 20]
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      stop
                  prizeFund = 0
                  if call.value <= 0:
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if prizeFund > 0:
                          call caller with:
                             value prizeFund wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  if invested[caller]:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if prizeFund > 0:
                          call caller with:
                             value prizeFund wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  if 20 != calldata.size:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if prizeFund > 0:
                          call caller with:
                             value prizeFund wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                  require mem[128 len 20] != caller
                  if invested[mem[128 len 20]] <= 0:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if prizeFund > 0:
                          call caller with:
                             value prizeFund wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  referrers[caller] = mem[128 len 20]
                  if not referrers[caller]:
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if prizeFund > 0:
                          call caller with:
                             value prizeFund wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  call referrers[caller] with:
                     value call.value / 10 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  lastInvestorAddress = caller
                  lastInvestedAt = block.number
                  atBlock[caller] = block.number
                  invested[caller] += call.value
                  totalInvested += call.value
                  if prizeFund <= 0:
                      stop
                  call caller with:
                     value prizeFund wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
          else:
              require 10^18 == call.value
              prizeFund += 7 * call.value / 100
              call stor0 with:
                 value call.value / 10 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              if invested[caller]:
                  if not referrers[caller]:
                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > (9 * eth.balance(this.address)) - (9 * prizeFund) / 10:
                          if lastInvestorAddress != caller:
                              if call.value <= 0:
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              if invested[caller]:
                                  if referrers[caller]:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              if 20 != calldata.size:
                                  if referrers[caller]:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                              require mem[128 len 20] != caller
                              if invested[mem[128 len 20]] <= 0:
                                  if not referrers[caller]:
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                                          stop
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  else:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                              else:
                                  referrers[caller] = mem[128 len 20]
                                  if referrers[caller]:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                  else:
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                                          stop
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                          else:
                              if block.number < lastInvestedAt + 42:
                                  if call.value <= 0:
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if invested[caller]:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if 20 != calldata.size:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] > 0:
                                      referrers[caller] = mem[128 len 20]
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      else:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                  else:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                      else:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                                              stop
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  prizeFund = 0
                                  if call.value <= 0:
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                          call caller with:
                                             value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if invested[caller]:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                          call caller with:
                                             value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if calldata.size == 20:
                                      mem[128 len calldata.size] = call.data[0 len calldata.size]
                                      require mem[128 len 20] != caller
                                      if invested[mem[128 len 20]] > 0:
                                          referrers[caller] = mem[128 len 20]
                                          if not referrers[caller]:
                                              lastInvestorAddress = caller
                                              lastInvestedAt = block.number
                                          else:
                                              call referrers[caller] with:
                                                 value call.value / 10 wei
                                                   gas 2300 * is_zero(value) wei
                                      else:
                                          if referrers[caller]:
                                              call referrers[caller] with:
                                                 value call.value / 10 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                          else:
                                              lastInvestorAddress = caller
                                              lastInvestedAt = block.number
                                              atBlock[caller] = block.number
                                              invested[caller] += call.value
                                              totalInvested += call.value
                                  else:
                                      if not referrers[caller]:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                              call caller with:
                                                 value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                          stop
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund <= 0:
                                          stop
                                      call caller with:
                                         value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                      else:
                          if lastInvestorAddress != caller:
                              if call.value <= 0:
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                      call caller with:
                                         value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              if invested[caller]:
                                  if referrers[caller]:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                      call caller with:
                                         value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              if 20 != calldata.size:
                                  if referrers[caller]:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                      call caller with:
                                         value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                              require mem[128 len 20] != caller
                              if invested[mem[128 len 20]] > 0:
                                  referrers[caller] = mem[128 len 20]
                                  if not referrers[caller]:
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 <= 0:
                                          stop
                                      call caller with:
                                         value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  else:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                              else:
                                  if not referrers[caller]:
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                          call caller with:
                                             value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 <= 0:
                                      stop
                                  call caller with:
                                     value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                          else:
                              if block.number < lastInvestedAt + 42:
                                  if call.value <= 0:
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                          call caller with:
                                             value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if invested[caller]:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                          call caller with:
                                             value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if 20 != calldata.size:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 > 0:
                                          call caller with:
                                             value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] <= 0:
                                      if not referrers[caller]:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 <= 0:
                                              stop
                                          call caller with:
                                             value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      else:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                  else:
                                      referrers[caller] = mem[128 len 20]
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                      else:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 <= 0:
                                              stop
                                          call caller with:
                                             value (block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  prizeFund = 0
                                  if call.value <= 0:
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                          call caller with:
                                             value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if invested[caller]:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                          call caller with:
                                             value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if 20 != calldata.size:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                          call caller with:
                                             value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] > 0:
                                      referrers[caller] = mem[128 len 20]
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      else:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                  else:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                      else:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund <= 0:
                                              stop
                                          call caller with:
                                             value ((block.number * 4 * invested[caller] / 100) - (atBlock[caller] * 4 * invested[caller] / 100) / 5900) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                  else:
                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > (9 * eth.balance(this.address)) - (9 * prizeFund) / 10:
                          if lastInvestorAddress != caller:
                              if call.value <= 0:
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              if invested[caller]:
                                  if referrers[caller]:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              if 20 != calldata.size:
                                  if referrers[caller]:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                              require mem[128 len 20] != caller
                              if invested[mem[128 len 20]] <= 0:
                                  if not referrers[caller]:
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                                          stop
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  else:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                              else:
                                  referrers[caller] = mem[128 len 20]
                                  if referrers[caller]:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                  else:
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                                          stop
                                      call caller with:
                                         value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                           gas 2300 * is_zero(value) wei
                          else:
                              if block.number < lastInvestedAt + 42:
                                  if call.value <= 0:
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if invested[caller]:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if 20 != calldata.size:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 > 0:
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] > 0:
                                      referrers[caller] = mem[128 len 20]
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      else:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                  else:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                      else:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 <= 0:
                                              stop
                                          call caller with:
                                             value (9 * eth.balance(this.address)) - (9 * prizeFund) / 10 wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  prizeFund = 0
                                  if call.value <= 0:
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                          call caller with:
                                             value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if invested[caller]:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                          call caller with:
                                             value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if calldata.size == 20:
                                      mem[128 len calldata.size] = call.data[0 len calldata.size]
                                      require mem[128 len 20] != caller
                                      if invested[mem[128 len 20]] > 0:
                                          referrers[caller] = mem[128 len 20]
                                          if not referrers[caller]:
                                              lastInvestorAddress = caller
                                              lastInvestedAt = block.number
                                          else:
                                              call referrers[caller] with:
                                                 value call.value / 10 wei
                                                   gas 2300 * is_zero(value) wei
                                      else:
                                          if referrers[caller]:
                                              call referrers[caller] with:
                                                 value call.value / 10 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                          else:
                                              lastInvestorAddress = caller
                                              lastInvestedAt = block.number
                                              atBlock[caller] = block.number
                                              invested[caller] += call.value
                                              totalInvested += call.value
                                  else:
                                      if not referrers[caller]:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund > 0:
                                              call caller with:
                                                 value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                          stop
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund <= 0:
                                          stop
                                      call caller with:
                                         value ((9 * eth.balance(this.address)) - (9 * prizeFund) / 10) + prizeFund wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                      else:
                          if lastInvestorAddress != caller:
                              if call.value <= 0:
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                      call caller with:
                                         value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              if invested[caller]:
                                  if referrers[caller]:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                      call caller with:
                                         value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              if 20 != calldata.size:
                                  if referrers[caller]:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                      call caller with:
                                         value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  stop
                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                              require mem[128 len 20] != caller
                              if invested[mem[128 len 20]] > 0:
                                  referrers[caller] = mem[128 len 20]
                                  if not referrers[caller]:
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 <= 0:
                                          stop
                                      call caller with:
                                         value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                  else:
                                      call referrers[caller] with:
                                         value call.value / 10 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                              else:
                                  if not referrers[caller]:
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                          call caller with:
                                             value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  call referrers[caller] with:
                                     value call.value / 10 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  lastInvestorAddress = caller
                                  lastInvestedAt = block.number
                                  atBlock[caller] = block.number
                                  invested[caller] += call.value
                                  totalInvested += call.value
                                  if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 <= 0:
                                      stop
                                  call caller with:
                                     value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                       gas 2300 * is_zero(value) wei
                          else:
                              if block.number < lastInvestedAt + 42:
                                  if call.value <= 0:
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                          call caller with:
                                             value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if invested[caller]:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                          call caller with:
                                             value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if 20 != calldata.size:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 > 0:
                                          call caller with:
                                             value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] <= 0:
                                      if not referrers[caller]:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 <= 0:
                                              stop
                                          call caller with:
                                             value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      else:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                  else:
                                      referrers[caller] = mem[128 len 20]
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                      else:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 <= 0:
                                              stop
                                          call caller with:
                                             value (block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900 wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  prizeFund = 0
                                  if call.value <= 0:
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                          call caller with:
                                             value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if invested[caller]:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                          call caller with:
                                             value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  if 20 != calldata.size:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      lastInvestorAddress = caller
                                      lastInvestedAt = block.number
                                      atBlock[caller] = block.number
                                      invested[caller] += call.value
                                      totalInvested += call.value
                                      if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund > 0:
                                          call caller with:
                                             value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      stop
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] > 0:
                                      referrers[caller] = mem[128 len 20]
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                      else:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                  else:
                                      if referrers[caller]:
                                          call referrers[caller] with:
                                             value call.value / 10 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                      else:
                                          lastInvestorAddress = caller
                                          lastInvestedAt = block.number
                                          atBlock[caller] = block.number
                                          invested[caller] += call.value
                                          totalInvested += call.value
                                          if ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund <= 0:
                                              stop
                                          call caller with:
                                             value ((block.number * 5 * invested[caller] / 100) - (atBlock[caller] * 5 * invested[caller] / 100) / 5900) + prizeFund wei
                                               gas 2300 * is_zero(value) wei
              else:
                  totalInvestors++
                  if lastInvestorAddress != caller:
                      if call.value > 0:
                          if not invested[caller]:
                              if calldata.size == 20:
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] > 0:
                                      referrers[caller] = mem[128 len 20]
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      stop
                  if block.number < lastInvestedAt + 42:
                      if call.value > 0:
                          if not invested[caller]:
                              if calldata.size == 20:
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  require mem[128 len 20] != caller
                                  if invested[mem[128 len 20]] > 0:
                                      referrers[caller] = mem[128 len 20]
                          if referrers[caller]:
                              call referrers[caller] with:
                                 value call.value / 10 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      stop
                  prizeFund = 0
                  if call.value <= 0:
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if prizeFund > 0:
                          call caller with:
                             value prizeFund wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  if invested[caller]:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if prizeFund > 0:
                          call caller with:
                             value prizeFund wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  if 20 != calldata.size:
                      if referrers[caller]:
                          call referrers[caller] with:
                             value call.value / 10 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if prizeFund > 0:
                          call caller with:
                             value prizeFund wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                      stop
                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                  require mem[128 len 20] != caller
                  if invested[mem[128 len 20]] <= 0:
                      if not referrers[caller]:
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if prizeFund > 0:
                              call caller with:
                                 value prizeFund wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      call referrers[caller] with:
                         value call.value / 10 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if prizeFund <= 0:
                          stop
                      call caller with:
                         value prizeFund wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                  else:
                      referrers[caller] = mem[128 len 20]
                      if not referrers[caller]:
                          lastInvestorAddress = caller
                          lastInvestedAt = block.number
                          atBlock[caller] = block.number
                          invested[caller] += call.value
                          totalInvested += call.value
                          if prizeFund > 0:
                              call caller with:
                                 value prizeFund wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                          stop
                      call referrers[caller] with:
                         value call.value / 10 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      lastInvestorAddress = caller
                      lastInvestedAt = block.number
                      atBlock[caller] = block.number
                      invested[caller] += call.value
                      totalInvested += call.value
                      if prizeFund <= 0:
                          stop
                      call caller with:
                         value prizeFund wei
                           gas 2300 * is_zero(value) wei
  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)


