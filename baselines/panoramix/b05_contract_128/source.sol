# Palkeoramix decompiler. 

def storage:
  invested is mapping of uint256 at storage 0
  atBlock is mapping of uint256 at storage 1
  stor2 is address at storage 2
  stor3 is uint256 at storage 3
  stor4 is address at storage 4
  stor5 is uint256 at storage 5
  stor6 is address at storage 6
  stor7 is uint256 at storage 7
  stor8 is uint256 at storage 8

def invested(address _param1): # not payable
  return invested[_param1]

def atBlock(address _param1): # not payable
  return atBlock[_param1]

#
#  Regular functions
#

def _fallback(?) payable: # default function
  if invested[caller]:
      if eth.balance(this.address) >= 10000 * 10^18:
          call caller with:
             value (block.number * 50 * invested[caller] / 1000) - (atBlock[caller] * 50 * invested[caller] / 1000) / 6100 wei
               gas 2300 * is_zero(value) wei
      else:
          if eth.balance(this.address) >= 7000 * 10^18:
              call caller with:
                 value (block.number * 47 * invested[caller] / 1000) - (atBlock[caller] * 47 * invested[caller] / 1000) / 6100 wei
                   gas 2300 * is_zero(value) wei
          else:
              if eth.balance(this.address) >= 5000 * 10^18:
                  call caller with:
                     value (block.number * 45 * invested[caller] / 1000) - (atBlock[caller] * 45 * invested[caller] / 1000) / 6100 wei
                       gas 2300 * is_zero(value) wei
              else:
                  if eth.balance(this.address) >= 3000 * 10^18:
                      call caller with:
                         value (block.number * 42 * invested[caller] / 1000) - (atBlock[caller] * 42 * invested[caller] / 1000) / 6100 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      if eth.balance(this.address) >= 1000 * 10^18:
                          call caller with:
                             value (block.number * 40 * invested[caller] / 1000) - (atBlock[caller] * 40 * invested[caller] / 1000) / 6100 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          if eth.balance(this.address) >= 500 * 10^18:
                              call caller with:
                                 value (block.number * 35 * invested[caller] / 1000) - (atBlock[caller] * 35 * invested[caller] / 1000) / 6100 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              if eth.balance(this.address) >= 200 * 10^18:
                                  call caller with:
                                     value (block.number * 30 * invested[caller] / 1000) - (atBlock[caller] * 30 * invested[caller] / 1000) / 6100 wei
                                       gas 2300 * is_zero(value) wei
                              else:
                                  if eth.balance(this.address) < 100 * 10^18:
                                      call caller with:
                                         value (block.number * 25 * invested[caller] / 1000) - (atBlock[caller] * 25 * invested[caller] / 1000) / 6100 wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      call caller with:
                                         value (block.number * 27 * invested[caller] / 1000) - (atBlock[caller] * 27 * invested[caller] / 1000) / 6100 wei
                                           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
  if call.value > 0:
      call stor2 with:
         value call.value * stor3 / 100 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      call stor4 with:
         value call.value * stor5 / 100 wei
           gas 2300 * is_zero(value) wei
      if not calldata.size:
          call stor6 with:
             value call.value * stor7 / 100 wei
               gas 2300 * is_zero(value) wei
      else:
          mem[128 len calldata.size] = call.data[0 len calldata.size]
          if caller == mem[128 len 20]:
              call stor6 with:
                 value call.value * stor7 / 100 wei
                   gas 2300 * is_zero(value) wei
          else:
              call caller with:
                 value call.value * stor8 / 100 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              call mem[128 len 20] with:
                 value call.value * stor7 / 100 wei
                   gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
  atBlock[caller] = block.number
  invested[caller] += call.value


