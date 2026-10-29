# Palkeoramix decompiler. 

def storage:
  invest is mapping of uint256 at storage 0
  percentage is mapping of uint256 at storage 1
  time_stamp is mapping of uint256 at storage 2
  stor3 is address at storage 3
  stor4 is uint256 at storage 4
  stor5 is uint256 at storage 5
  stor6 is uint256 at storage 6
  payment_delay is uint256 at storage 7
  count_investors is uint256 at storage 8

def invest(address addr): # not payable
  return invest[addr]

def time_stamp(address _param1): # not payable
  return time_stamp[_param1]

def count_investors(): # not payable
  return count_investors

def percentage(address _param1): # not payable
  return percentage[_param1]

def payment_delay(): # not payable
  return payment_delay

#
#  Regular functions
#

def elapsedTime(): # not payable
  require time_stamp[caller] <= block.timestamp
  require payment_delay > 0
  require payment_delay
  return (block.timestamp - time_stamp[caller] / payment_delay)

def _fallback(?) payable: # default function
  if call.value <= 0:
      if not call.value:
          require time_stamp[caller] <= block.timestamp
          require payment_delay > 0
          require payment_delay
          if block.timestamp - time_stamp[caller] / payment_delay <= 0:
              revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'You can receive payment 1 time per hour'
          if eth.balance(this.address) >= 4000 * 10^18:
              if not invest[caller]:
                  time_stamp[caller] = block.timestamp
                  call caller with:
                       gas 2300 wei
              else:
                  require invest[caller]
                  require 2500 * invest[caller] / invest[caller] == 2500
                  if not 2500 * invest[caller] / 10^6:
                      time_stamp[caller] = block.timestamp
                      call caller with:
                           gas 2300 wei
                  else:
                      require 2500 * invest[caller] / 10^6
                      require 2500 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay / 2500 * invest[caller] / 10^6 == block.timestamp - time_stamp[caller] / payment_delay
                      percentage[caller] += 2500 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay
                      time_stamp[caller] = block.timestamp
                      call caller with:
                         value 2500 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay wei
                           gas 2300 * is_zero(value) wei
          else:
              if eth.balance(this.address) >= 2000 * 10^18:
                  if not invest[caller]:
                      time_stamp[caller] = block.timestamp
                      call caller with:
                           gas 2300 wei
                  else:
                      require invest[caller]
                      require 2083 * invest[caller] / invest[caller] == 2083
                      if not 2083 * invest[caller] / 10^6:
                          time_stamp[caller] = block.timestamp
                          call caller with:
                               gas 2300 wei
                      else:
                          require 2083 * invest[caller] / 10^6
                          require 2083 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay / 2083 * invest[caller] / 10^6 == block.timestamp - time_stamp[caller] / payment_delay
                          percentage[caller] += 2083 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay
                          time_stamp[caller] = block.timestamp
                          call caller with:
                             value 2083 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay wei
                               gas 2300 * is_zero(value) wei
              else:
                  if eth.balance(this.address) >= 1000 * 10^18:
                      if not invest[caller]:
                          time_stamp[caller] = block.timestamp
                          call caller with:
                               gas 2300 wei
                      else:
                          require invest[caller]
                          require 1875 * invest[caller] / invest[caller] == 1875
                          if not 1875 * invest[caller] / 10^6:
                              time_stamp[caller] = block.timestamp
                              call caller with:
                                   gas 2300 wei
                          else:
                              require 1875 * invest[caller] / 10^6
                              require 1875 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay / 1875 * invest[caller] / 10^6 == block.timestamp - time_stamp[caller] / payment_delay
                              percentage[caller] += 1875 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay
                              time_stamp[caller] = block.timestamp
                              call caller with:
                                 value 1875 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay wei
                                   gas 2300 * is_zero(value) wei
                  else:
                      if eth.balance(this.address) >= 500 * 10^18:
                          if not invest[caller]:
                              time_stamp[caller] = block.timestamp
                              call caller with:
                                   gas 2300 wei
                          else:
                              require invest[caller]
                              require 1666 * invest[caller] / invest[caller] == 1666
                              if not 1666 * invest[caller] / 10^6:
                                  time_stamp[caller] = block.timestamp
                                  call caller with:
                                       gas 2300 wei
                              else:
                                  require 1666 * invest[caller] / 10^6
                                  require 1666 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay / 1666 * invest[caller] / 10^6 == block.timestamp - time_stamp[caller] / payment_delay
                                  percentage[caller] += 1666 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay
                                  time_stamp[caller] = block.timestamp
                                  call caller with:
                                     value 1666 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay wei
                                       gas 2300 * is_zero(value) wei
                      else:
                          if eth.balance(this.address) >= 400 * 10^18:
                              if not invest[caller]:
                                  time_stamp[caller] = block.timestamp
                                  call caller with:
                                       gas 2300 wei
                              else:
                                  require invest[caller]
                                  require 1583 * invest[caller] / invest[caller] == 1583
                                  if not 1583 * invest[caller] / 10^6:
                                      time_stamp[caller] = block.timestamp
                                      call caller with:
                                           gas 2300 wei
                                  else:
                                      require 1583 * invest[caller] / 10^6
                                      require 1583 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay / 1583 * invest[caller] / 10^6 == block.timestamp - time_stamp[caller] / payment_delay
                                      percentage[caller] += 1583 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay
                                      time_stamp[caller] = block.timestamp
                                      call caller with:
                                         value 1583 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay wei
                                           gas 2300 * is_zero(value) wei
                          else:
                              if eth.balance(this.address) >= 300 * 10^18:
                                  if not invest[caller]:
                                      time_stamp[caller] = block.timestamp
                                      call caller with:
                                           gas 2300 wei
                                  else:
                                      require invest[caller]
                                      require 1500 * invest[caller] / invest[caller] == 1500
                                      if not 1500 * invest[caller] / 10^6:
                                          time_stamp[caller] = block.timestamp
                                          call caller with:
                                               gas 2300 wei
                                      else:
                                          require 1500 * invest[caller] / 10^6
                                          require 1500 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay / 1500 * invest[caller] / 10^6 == block.timestamp - time_stamp[caller] / payment_delay
                                          percentage[caller] += 1500 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay
                                          time_stamp[caller] = block.timestamp
                                          call caller with:
                                             value 1500 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay wei
                                               gas 2300 * is_zero(value) wei
                              else:
                                  if eth.balance(this.address) >= 200 * 10^18:
                                      if not invest[caller]:
                                          time_stamp[caller] = block.timestamp
                                          call caller with:
                                               gas 2300 wei
                                      else:
                                          require invest[caller]
                                          require 1416 * invest[caller] / invest[caller] == 1416
                                          if not 1416 * invest[caller] / 10^6:
                                              time_stamp[caller] = block.timestamp
                                              call caller with:
                                                   gas 2300 wei
                                          else:
                                              require 1416 * invest[caller] / 10^6
                                              require 1416 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay / 1416 * invest[caller] / 10^6 == block.timestamp - time_stamp[caller] / payment_delay
                                              percentage[caller] += 1416 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay
                                              time_stamp[caller] = block.timestamp
                                              call caller with:
                                                 value 1416 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay wei
                                                   gas 2300 * is_zero(value) wei
                                  else:
                                      if eth.balance(this.address) < 100 * 10^18:
                                          if not invest[caller]:
                                              time_stamp[caller] = block.timestamp
                                              call caller with:
                                                   gas 2300 wei
                                          else:
                                              require invest[caller]
                                              require 1250 * invest[caller] / invest[caller] == 1250
                                              if not 1250 * invest[caller] / 10^6:
                                                  time_stamp[caller] = block.timestamp
                                                  call caller with:
                                                       gas 2300 wei
                                              else:
                                                  require 1250 * invest[caller] / 10^6
                                                  require 1250 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay / 1250 * invest[caller] / 10^6 == block.timestamp - time_stamp[caller] / payment_delay
                                                  percentage[caller] += 1250 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay
                                                  time_stamp[caller] = block.timestamp
                                                  call caller with:
                                                     value 1250 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay wei
                                                       gas 2300 * is_zero(value) wei
                                      else:
                                          if not invest[caller]:
                                              time_stamp[caller] = block.timestamp
                                              call caller with:
                                                   gas 2300 wei
                                          else:
                                              require invest[caller]
                                              require 1333 * invest[caller] / invest[caller] == 1333
                                              if not 1333 * invest[caller] / 10^6:
                                                  time_stamp[caller] = block.timestamp
                                                  call caller with:
                                                       gas 2300 wei
                                              else:
                                                  require 1333 * invest[caller] / 10^6
                                                  require 1333 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay / 1333 * invest[caller] / 10^6 == block.timestamp - time_stamp[caller] / payment_delay
                                                  percentage[caller] += 1333 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay
                                                  time_stamp[caller] = block.timestamp
                                                  call caller with:
                                                     value 1333 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay wei
                                                       gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
      stop
  if invest[caller] <= 0:
      if calldata.size <= 0:
          call stor3 with:
             value call.value * stor5 / 100 wei
               gas 2300 * is_zero(value) wei
      else:
          mem[128 len calldata.size] = call.data[0 len calldata.size]
          if mem[128 len 20] == caller:
              call stor3 with:
                 value call.value * stor5 / 100 wei
                   gas 2300 * is_zero(value) wei
          else:
              call caller with:
                 value call.value * stor6 / 100 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              call mem[128 len 20] with:
                 value call.value * stor5 / 100 wei
                   gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      if not invest[caller]:
          count_investors++
      if not call.value:
          call stor3 with:
               gas 2300 wei
      else:
          require call.value
          require call.value * stor4 / call.value == stor4
          call stor3 with:
             value call.value * stor4 / 100 wei
               gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      invest[caller] += call.value
      time_stamp[caller] = block.timestamp
      stop
  require time_stamp[caller] <= block.timestamp
  require payment_delay > 0
  require payment_delay
  if block.timestamp - time_stamp[caller] / payment_delay <= 0:
      if calldata.size <= 0:
          call stor3 with:
             value call.value * stor5 / 100 wei
               gas 2300 * is_zero(value) wei
      else:
          mem[128 len calldata.size] = call.data[0 len calldata.size]
          if mem[128 len 20] == caller:
              call stor3 with:
                 value call.value * stor5 / 100 wei
                   gas 2300 * is_zero(value) wei
          else:
              call caller with:
                 value call.value * stor6 / 100 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              call mem[128 len 20] with:
                 value call.value * stor5 / 100 wei
                   gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      if not invest[caller]:
          count_investors++
      if not call.value:
          call stor3 with:
               gas 2300 wei
      else:
          require call.value
          require call.value * stor4 / call.value == stor4
          call stor3 with:
             value call.value * stor4 / 100 wei
               gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      invest[caller] += call.value
      time_stamp[caller] = block.timestamp
      stop
  require time_stamp[caller] <= block.timestamp
  require payment_delay > 0
  require payment_delay
  if block.timestamp - time_stamp[caller] / payment_delay <= 0:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 'You can receive payment 1 time per hour'
  if eth.balance(this.address) >= 4000 * 10^18:
      if not invest[caller]:
          time_stamp[caller] = block.timestamp
          call caller with:
               gas 2300 wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          if calldata.size <= 0:
              call stor3 with:
                 value call.value * stor5 / 100 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              if not invest[caller]:
                  count_investors++
              if not call.value:
                  call stor3 with:
                       gas 2300 wei
              else:
                  require call.value
                  require call.value * stor4 / call.value == stor4
                  call stor3 with:
                     value call.value * stor4 / 100 wei
                       gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              invest[caller] += call.value
              time_stamp[caller] = block.timestamp
              stop
          mem[128 len calldata.size] = call.data[0 len calldata.size]
          if mem[128 len 20] == caller:
              call stor3 with:
                 value call.value * stor5 / 100 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              if not invest[caller]:
                  count_investors++
              if not call.value:
                  call stor3 with:
                       gas 2300 wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  invest[caller] += call.value
                  time_stamp[caller] = block.timestamp
                  stop
              require call.value
              require call.value * stor4 / call.value == stor4
              call stor3 with:
                 value call.value * stor4 / 100 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              invest[caller] += call.value
              time_stamp[caller] = block.timestamp
          else:
              call caller with:
                 value call.value * stor6 / 100 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              call mem[128 len 20] with:
                 value call.value * stor5 / 100 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              if invest[caller]:
                  if call.value:
                      require call.value
                      require call.value * stor4 / call.value == stor4
                      call stor3 with:
                         value call.value * stor4 / 100 wei
                           gas 2300 * is_zero(value) wei
                  else:
                      call stor3 with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      invest[caller] += call.value
                      time_stamp[caller] = block.timestamp
              else:
                  count_investors++
                  if call.value:
                      require call.value
                      require call.value * stor4 / call.value == stor4
                  else:
                      call stor3 with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      invest[caller] += call.value
                      time_stamp[caller] = block.timestamp
      else:
          require invest[caller]
          require 2500 * invest[caller] / invest[caller] == 2500
          if not 2500 * invest[caller] / 10^6:
              time_stamp[caller] = block.timestamp
              call caller with:
                   gas 2300 wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              if calldata.size <= 0:
                  call stor3 with:
                     value call.value * stor5 / 100 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  if not invest[caller]:
                      count_investors++
                  if not call.value:
                      call stor3 with:
                           gas 2300 wei
                  else:
                      require call.value
                      require call.value * stor4 / call.value == stor4
                      call stor3 with:
                         value call.value * stor4 / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  invest[caller] += call.value
                  time_stamp[caller] = block.timestamp
                  stop
              mem[128 len calldata.size] = call.data[0 len calldata.size]
              if mem[128 len 20] == caller:
                  call stor3 with:
                     value call.value * stor5 / 100 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  if invest[caller]:
                      if call.value:
                          require call.value
                          require call.value * stor4 / call.value == stor4
                          call stor3 with:
                             value call.value * stor4 / 100 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          call stor3 with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          invest[caller] += call.value
                          time_stamp[caller] = block.timestamp
                  else:
                      count_investors++
                      if call.value:
                          require call.value
                          require call.value * stor4 / call.value == stor4
                      else:
                          call stor3 with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          invest[caller] += call.value
                          time_stamp[caller] = block.timestamp
              else:
                  call caller with:
                     value call.value * stor6 / 100 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  call mem[128 len 20] with:
                     value call.value * stor5 / 100 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  if invest[caller]:
                      if call.value:
                          require call.value
                          require call.value * stor4 / call.value == stor4
                      else:
                          call stor3 with:
                               gas 2300 wei
                  else:
                      count_investors++
                      if call.value:
                          require call.value
                          require call.value * stor4 / call.value == stor4
          else:
              require 2500 * invest[caller] / 10^6
              require 2500 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay / 2500 * invest[caller] / 10^6 == block.timestamp - time_stamp[caller] / payment_delay
              percentage[caller] += 2500 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay
              time_stamp[caller] = block.timestamp
              call caller with:
                 value 2500 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              if calldata.size <= 0:
                  call stor3 with:
                     value call.value * stor5 / 100 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  if not invest[caller]:
                      count_investors++
                  if not call.value:
                      call stor3 with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      invest[caller] += call.value
                      time_stamp[caller] = block.timestamp
                      stop
                  require call.value
                  require call.value * stor4 / call.value == stor4
                  call stor3 with:
                     value call.value * stor4 / 100 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  invest[caller] += call.value
                  time_stamp[caller] = block.timestamp
              else:
                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                  if mem[128 len 20] == caller:
                      call stor3 with:
                         value call.value * stor5 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if invest[caller]:
                          if call.value:
                              require call.value
                              require call.value * stor4 / call.value == stor4
                          else:
                              call stor3 with:
                                   gas 2300 wei
                      else:
                          count_investors++
                          if call.value:
                              require call.value
                              require call.value * stor4 / call.value == stor4
                  else:
                      call caller with:
                         value call.value * stor6 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      call mem[128 len 20] with:
                         value call.value * stor5 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if not invest[caller]:
                          count_investors++
                      if call.value:
                          require call.value
                          require call.value * stor4 / call.value == stor4
  else:
      if eth.balance(this.address) >= 2000 * 10^18:
          if not invest[caller]:
              time_stamp[caller] = block.timestamp
              call caller with:
                   gas 2300 wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              if calldata.size <= 0:
                  call stor3 with:
                     value call.value * stor5 / 100 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  if not invest[caller]:
                      count_investors++
                  if not call.value:
                      call stor3 with:
                           gas 2300 wei
                  else:
                      require call.value
                      require call.value * stor4 / call.value == stor4
                      call stor3 with:
                         value call.value * stor4 / 100 wei
                           gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  invest[caller] += call.value
                  time_stamp[caller] = block.timestamp
                  stop
              mem[128 len calldata.size] = call.data[0 len calldata.size]
              if mem[128 len 20] == caller:
                  call stor3 with:
                     value call.value * stor5 / 100 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  if not invest[caller]:
                      count_investors++
                      if call.value:
                          require call.value
                          require call.value * stor4 / call.value == stor4
                          call stor3 with:
                             value call.value * stor4 / 100 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          call stor3 with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          invest[caller] += call.value
                          time_stamp[caller] = block.timestamp
                  else:
                      if not call.value:
                          call stor3 with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          invest[caller] += call.value
                          time_stamp[caller] = block.timestamp
                          stop
                      require call.value
                      require call.value * stor4 / call.value == stor4
                      call stor3 with:
                         value call.value * stor4 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      invest[caller] += call.value
                      time_stamp[caller] = block.timestamp
              else:
                  call caller with:
                     value call.value * stor6 / 100 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  call mem[128 len 20] with:
                     value call.value * stor5 / 100 wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  if not invest[caller]:
                      count_investors++
                      if call.value:
                          require call.value
                          require call.value * stor4 / call.value == stor4
                      else:
                          call stor3 with:
                               gas 2300 wei
                  else:
                      if call.value:
                          require call.value
                          require call.value * stor4 / call.value == stor4
                      else:
                          call stor3 with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          invest[caller] += call.value
                          time_stamp[caller] = block.timestamp
          else:
              require invest[caller]
              require 2083 * invest[caller] / invest[caller] == 2083
              if not 2083 * invest[caller] / 10^6:
                  time_stamp[caller] = block.timestamp
                  call caller with:
                       gas 2300 wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  if calldata.size <= 0:
                      call stor3 with:
                         value call.value * stor5 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if invest[caller]:
                          if not call.value:
                              call stor3 with:
                                   gas 2300 wei
                          else:
                              require call.value
                              require call.value * stor4 / call.value == stor4
                              call stor3 with:
                                 value call.value * stor4 / 100 wei
                                   gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          invest[caller] += call.value
                          time_stamp[caller] = block.timestamp
                          stop
                      count_investors++
                      if not call.value:
                          call stor3 with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          invest[caller] += call.value
                          time_stamp[caller] = block.timestamp
                          stop
                      require call.value
                      require call.value * stor4 / call.value == stor4
                      call stor3 with:
                         value call.value * stor4 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      invest[caller] += call.value
                      time_stamp[caller] = block.timestamp
                  else:
                      mem[128 len calldata.size] = call.data[0 len calldata.size]
                      if mem[128 len 20] == caller:
                          call stor3 with:
                             value call.value * stor5 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          if not invest[caller]:
                              count_investors++
                              if call.value:
                                  require call.value
                                  require call.value * stor4 / call.value == stor4
                              else:
                                  call stor3 with:
                                       gas 2300 wei
                          else:
                              if call.value:
                                  require call.value
                                  require call.value * stor4 / call.value == stor4
                              else:
                                  call stor3 with:
                                       gas 2300 wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  invest[caller] += call.value
                                  time_stamp[caller] = block.timestamp
                      else:
                          call caller with:
                             value call.value * stor6 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          call mem[128 len 20] with:
                             value call.value * stor5 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          if not invest[caller]:
                              count_investors++
                          if call.value:
                              require call.value
                              require call.value * stor4 / call.value == stor4
              else:
                  require 2083 * invest[caller] / 10^6
                  require 2083 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay / 2083 * invest[caller] / 10^6 == block.timestamp - time_stamp[caller] / payment_delay
                  percentage[caller] += 2083 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay
                  time_stamp[caller] = block.timestamp
                  call caller with:
                     value 2083 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  if calldata.size <= 0:
                      call stor3 with:
                         value call.value * stor5 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if not invest[caller]:
                          count_investors++
                          if call.value:
                              require call.value
                              require call.value * stor4 / call.value == stor4
                              call stor3 with:
                                 value call.value * stor4 / 100 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              call stor3 with:
                                   gas 2300 wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              invest[caller] += call.value
                              time_stamp[caller] = block.timestamp
                      else:
                          if not call.value:
                              call stor3 with:
                                   gas 2300 wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              invest[caller] += call.value
                              time_stamp[caller] = block.timestamp
                              stop
                          require call.value
                          require call.value * stor4 / call.value == stor4
                          call stor3 with:
                             value call.value * stor4 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          invest[caller] += call.value
                          time_stamp[caller] = block.timestamp
                  else:
                      mem[128 len calldata.size] = call.data[0 len calldata.size]
                      if mem[128 len 20] == caller:
                          call stor3 with:
                             value call.value * stor5 / 100 wei
                               gas 2300 * is_zero(value) wei
                      else:
                          call caller with:
                             value call.value * stor6 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          call mem[128 len 20] with:
                             value call.value * stor5 / 100 wei
                               gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if not invest[caller]:
                          count_investors++
                      if call.value:
                          require call.value
                          require call.value * stor4 / call.value == stor4
      else:
          if eth.balance(this.address) >= 1000 * 10^18:
              if not invest[caller]:
                  time_stamp[caller] = block.timestamp
                  call caller with:
                       gas 2300 wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  if calldata.size <= 0:
                      call stor3 with:
                         value call.value * stor5 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if not invest[caller]:
                          count_investors++
                      if not call.value:
                          call stor3 with:
                               gas 2300 wei
                      else:
                          require call.value
                          require call.value * stor4 / call.value == stor4
                          call stor3 with:
                             value call.value * stor4 / 100 wei
                               gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      invest[caller] += call.value
                      time_stamp[caller] = block.timestamp
                      stop
                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                  if mem[128 len 20] == caller:
                      call stor3 with:
                         value call.value * stor5 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if invest[caller]:
                          if call.value:
                              require call.value
                              require call.value * stor4 / call.value == stor4
                              call stor3 with:
                                 value call.value * stor4 / 100 wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              call stor3 with:
                                   gas 2300 wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              invest[caller] += call.value
                              time_stamp[caller] = block.timestamp
                      else:
                          count_investors++
                          if call.value:
                              require call.value
                              require call.value * stor4 / call.value == stor4
                          else:
                              call stor3 with:
                                   gas 2300 wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              invest[caller] += call.value
                              time_stamp[caller] = block.timestamp
                  else:
                      call caller with:
                         value call.value * stor6 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      call mem[128 len 20] with:
                         value call.value * stor5 / 100 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if invest[caller]:
                          if call.value:
                              require call.value
                              require call.value * stor4 / call.value == stor4
                          else:
                              call stor3 with:
                                   gas 2300 wei
                      else:
                          count_investors++
                          if call.value:
                              require call.value
                              require call.value * stor4 / call.value == stor4
              else:
                  require invest[caller]
                  require 1875 * invest[caller] / invest[caller] == 1875
                  if not 1875 * invest[caller] / 10^6:
                      time_stamp[caller] = block.timestamp
                      call caller with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if calldata.size <= 0:
                          call stor3 with:
                             value call.value * stor5 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          if not invest[caller]:
                              count_investors++
                          if not call.value:
                              call stor3 with:
                                   gas 2300 wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              invest[caller] += call.value
                              time_stamp[caller] = block.timestamp
                              stop
                          require call.value
                          require call.value * stor4 / call.value == stor4
                          call stor3 with:
                             value call.value * stor4 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          invest[caller] += call.value
                          time_stamp[caller] = block.timestamp
                      else:
                          mem[128 len calldata.size] = call.data[0 len calldata.size]
                          if mem[128 len 20] == caller:
                              call stor3 with:
                                 value call.value * stor5 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              if invest[caller]:
                                  if call.value:
                                      require call.value
                                      require call.value * stor4 / call.value == stor4
                                  else:
                                      call stor3 with:
                                           gas 2300 wei
                              else:
                                  count_investors++
                                  if call.value:
                                      require call.value
                                      require call.value * stor4 / call.value == stor4
                          else:
                              call caller with:
                                 value call.value * stor6 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              call mem[128 len 20] with:
                                 value call.value * stor5 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              if not invest[caller]:
                                  count_investors++
                              if call.value:
                                  require call.value
                                  require call.value * stor4 / call.value == stor4
                  else:
                      require 1875 * invest[caller] / 10^6
                      require 1875 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay / 1875 * invest[caller] / 10^6 == block.timestamp - time_stamp[caller] / payment_delay
                      percentage[caller] += 1875 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay
                      time_stamp[caller] = block.timestamp
                      call caller with:
                         value 1875 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if calldata.size <= 0:
                          call stor3 with:
                             value call.value * stor5 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          if invest[caller]:
                              if call.value:
                                  require call.value
                                  require call.value * stor4 / call.value == stor4
                                  call stor3 with:
                                     value call.value * stor4 / 100 wei
                                       gas 2300 * is_zero(value) wei
                              else:
                                  call stor3 with:
                                       gas 2300 wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  invest[caller] += call.value
                                  time_stamp[caller] = block.timestamp
                          else:
                              count_investors++
                              if call.value:
                                  require call.value
                                  require call.value * stor4 / call.value == stor4
                              else:
                                  call stor3 with:
                                       gas 2300 wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  invest[caller] += call.value
                                  time_stamp[caller] = block.timestamp
                      else:
                          mem[128 len calldata.size] = call.data[0 len calldata.size]
                          if mem[128 len 20] == caller:
                              call stor3 with:
                                 value call.value * stor5 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              if not invest[caller]:
                                  count_investors++
                              if call.value:
                                  require call.value
                                  require call.value * stor4 / call.value == stor4
                          else:
                              call caller with:
                                 value call.value * stor6 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              call mem[128 len 20] with:
                                 value call.value * stor5 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              if invest[caller]:
                                  if call.value:
                                      require call.value
                                      require call.value * stor4 / call.value == stor4
                              else:
                                  count_investors++
                                  if call.value:
                                      require call.value
          else:
              if eth.balance(this.address) >= 500 * 10^18:
                  if not invest[caller]:
                      time_stamp[caller] = block.timestamp
                      call caller with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      if calldata.size <= 0:
                          call stor3 with:
                             value call.value * stor5 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          if invest[caller]:
                              if not call.value:
                                  call stor3 with:
                                       gas 2300 wei
                              else:
                                  require call.value
                                  require call.value * stor4 / call.value == stor4
                                  call stor3 with:
                                     value call.value * stor4 / 100 wei
                                       gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              invest[caller] += call.value
                              time_stamp[caller] = block.timestamp
                              stop
                          count_investors++
                          if not call.value:
                              call stor3 with:
                                   gas 2300 wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              invest[caller] += call.value
                              time_stamp[caller] = block.timestamp
                              stop
                          require call.value
                          require call.value * stor4 / call.value == stor4
                          call stor3 with:
                             value call.value * stor4 / 100 wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          invest[caller] += call.value
                          time_stamp[caller] = block.timestamp
                      else:
                          mem[128 len calldata.size] = call.data[0 len calldata.size]
                          if mem[128 len 20] == caller:
                              call stor3 with:
                                 value call.value * stor5 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              if not invest[caller]:
                                  count_investors++
                                  if call.value:
                                      require call.value
                                      require call.value * stor4 / call.value == stor4
                                  else:
                                      call stor3 with:
                                           gas 2300 wei
                              else:
                                  if call.value:
                                      require call.value
                                      require call.value * stor4 / call.value == stor4
                                  else:
                                      call stor3 with:
                                           gas 2300 wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      invest[caller] += call.value
                                      time_stamp[caller] = block.timestamp
                          else:
                              call caller with:
                                 value call.value * stor6 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              call mem[128 len 20] with:
                                 value call.value * stor5 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              if not invest[caller]:
                                  count_investors++
                              if call.value:
                                  require call.value
                                  require call.value * stor4 / call.value == stor4
                  else:
                      require invest[caller]
                      require 1666 * invest[caller] / invest[caller] == 1666
                      if not 1666 * invest[caller] / 10^6:
                          time_stamp[caller] = block.timestamp
                          call caller with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          if calldata.size <= 0:
                              call stor3 with:
                                 value call.value * stor5 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              if not invest[caller]:
                                  count_investors++
                                  if call.value:
                                      require call.value
                                      require call.value * stor4 / call.value == stor4
                                      call stor3 with:
                                         value call.value * stor4 / 100 wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      call stor3 with:
                                           gas 2300 wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      invest[caller] += call.value
                                      time_stamp[caller] = block.timestamp
                              else:
                                  if not call.value:
                                      call stor3 with:
                                           gas 2300 wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      invest[caller] += call.value
                                      time_stamp[caller] = block.timestamp
                                      stop
                                  require call.value
                                  require call.value * stor4 / call.value == stor4
                                  call stor3 with:
                                     value call.value * stor4 / 100 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  invest[caller] += call.value
                                  time_stamp[caller] = block.timestamp
                          else:
                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                              if mem[128 len 20] == caller:
                                  call stor3 with:
                                     value call.value * stor5 / 100 wei
                                       gas 2300 * is_zero(value) wei
                              else:
                                  call caller with:
                                     value call.value * stor6 / 100 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  call mem[128 len 20] with:
                                     value call.value * stor5 / 100 wei
                                       gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              if not invest[caller]:
                                  count_investors++
                              if call.value:
                                  require call.value
                                  require call.value * stor4 / call.value == stor4
                      else:
                          require 1666 * invest[caller] / 10^6
                          require 1666 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay / 1666 * invest[caller] / 10^6 == block.timestamp - time_stamp[caller] / payment_delay
                          percentage[caller] += 1666 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay
                          time_stamp[caller] = block.timestamp
                          call caller with:
                             value 1666 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          if calldata.size <= 0:
                              call stor3 with:
                                 value call.value * stor5 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              if not invest[caller]:
                                  count_investors++
                                  if call.value:
                                      require call.value
                                      require call.value * stor4 / call.value == stor4
                                  else:
                                      call stor3 with:
                                           gas 2300 wei
                              else:
                                  if call.value:
                                      require call.value
                                      require call.value * stor4 / call.value == stor4
                                  else:
                                      call stor3 with:
                                           gas 2300 wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      invest[caller] += call.value
                                      time_stamp[caller] = block.timestamp
                          else:
                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                              if mem[128 len 20] == caller:
                                  call stor3 with:
                                     value call.value * stor5 / 100 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  if not invest[caller]:
                                      count_investors++
                                  if call.value:
                                      require call.value
                                      require call.value * stor4 / call.value == stor4
                              else:
                                  call caller with:
                                     value call.value * stor6 / 100 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  call mem[128 len 20] with:
                                     value call.value * stor5 / 100 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  if invest[caller]:
                                      if call.value:
                                          require call.value
                                  else:
                                      count_investors++
                                      if call.value:
              else:
                  if eth.balance(this.address) >= 400 * 10^18:
                      if not invest[caller]:
                          time_stamp[caller] = block.timestamp
                          call caller with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          if calldata.size <= 0:
                              call stor3 with:
                                 value call.value * stor5 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              if not invest[caller]:
                                  count_investors++
                              if not call.value:
                                  call stor3 with:
                                       gas 2300 wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  invest[caller] += call.value
                                  time_stamp[caller] = block.timestamp
                                  stop
                              require call.value
                              require call.value * stor4 / call.value == stor4
                              call stor3 with:
                                 value call.value * stor4 / 100 wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              invest[caller] += call.value
                              time_stamp[caller] = block.timestamp
                          else:
                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                              if mem[128 len 20] == caller:
                                  call stor3 with:
                                     value call.value * stor5 / 100 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  if invest[caller]:
                                      if call.value:
                                          require call.value
                                          require call.value * stor4 / call.value == stor4
                                      else:
                                          call stor3 with:
                                               gas 2300 wei
                                  else:
                                      count_investors++
                                      if call.value:
                                          require call.value
                                          require call.value * stor4 / call.value == stor4
                              else:
                                  call caller with:
                                     value call.value * stor6 / 100 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  call mem[128 len 20] with:
                                     value call.value * stor5 / 100 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  if not invest[caller]:
                                      count_investors++
                                  if call.value:
                                      require call.value
                                      require call.value * stor4 / call.value == stor4
                      else:
                          require invest[caller]
                          require 1583 * invest[caller] / invest[caller] == 1583
                          if not 1583 * invest[caller] / 10^6:
                              time_stamp[caller] = block.timestamp
                              call caller with:
                                   gas 2300 wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              if calldata.size <= 0:
                                  call stor3 with:
                                     value call.value * stor5 / 100 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  if invest[caller]:
                                      if call.value:
                                          require call.value
                                          require call.value * stor4 / call.value == stor4
                                          call stor3 with:
                                             value call.value * stor4 / 100 wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          call stor3 with:
                                               gas 2300 wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          invest[caller] += call.value
                                          time_stamp[caller] = block.timestamp
                                  else:
                                      count_investors++
                                      if call.value:
                                          require call.value
                                          require call.value * stor4 / call.value == stor4
                                      else:
                                          call stor3 with:
                                               gas 2300 wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          invest[caller] += call.value
                                          time_stamp[caller] = block.timestamp
                              else:
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  if mem[128 len 20] == caller:
                                      call stor3 with:
                                         value call.value * stor5 / 100 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      if not invest[caller]:
                                          count_investors++
                                      if call.value:
                                          require call.value
                                          require call.value * stor4 / call.value == stor4
                                  else:
                                      call caller with:
                                         value call.value * stor6 / 100 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      call mem[128 len 20] with:
                                         value call.value * stor5 / 100 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      if invest[caller]:
                                          if call.value:
                                              require call.value
                                              require call.value * stor4 / call.value == stor4
                                      else:
                                          count_investors++
                                          if call.value:
                                              require call.value
                          else:
                              require 1583 * invest[caller] / 10^6
                              require 1583 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay / 1583 * invest[caller] / 10^6 == block.timestamp - time_stamp[caller] / payment_delay
                              percentage[caller] += 1583 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay
                              time_stamp[caller] = block.timestamp
                              call caller with:
                                 value 1583 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              if calldata.size <= 0:
                                  call stor3 with:
                                     value call.value * stor5 / 100 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  if invest[caller]:
                                      if call.value:
                                          require call.value
                                          require call.value * stor4 / call.value == stor4
                                      else:
                                          call stor3 with:
                                               gas 2300 wei
                                  else:
                                      count_investors++
                                      if call.value:
                                          require call.value
                                          require call.value * stor4 / call.value == stor4
                              else:
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  if mem[128 len 20] == caller:
                                      call stor3 with:
                                         value call.value * stor5 / 100 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      if invest[caller]:
                                          if call.value:
                                              require call.value
                                              require call.value * stor4 / call.value == stor4
                                      else:
                                          count_investors++
                                          if call.value:
                                              require call.value
                                  else:
                                      call caller with:
                                         value call.value * stor6 / 100 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      call mem[128 len 20] with:
                                         value call.value * stor5 / 100 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      if invest[caller]:
                                          if call.value:
                                      else:
                                          count_investors++
                  else:
                      if eth.balance(this.address) >= 300 * 10^18:
                          if not invest[caller]:
                              time_stamp[caller] = block.timestamp
                              call caller with:
                                   gas 2300 wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              if calldata.size <= 0:
                                  call stor3 with:
                                     value call.value * stor5 / 100 wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  if not invest[caller]:
                                      count_investors++
                                      if call.value:
                                          require call.value
                                          require call.value * stor4 / call.value == stor4
                                          call stor3 with:
                                             value call.value * stor4 / 100 wei
                                               gas 2300 * is_zero(value) wei
                                      else:
                                          call stor3 with:
                                               gas 2300 wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          invest[caller] += call.value
                                          time_stamp[caller] = block.timestamp
                                  else:
                                      if not call.value:
                                          call stor3 with:
                                               gas 2300 wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          invest[caller] += call.value
                                          time_stamp[caller] = block.timestamp
                                          stop
                                      require call.value
                                      require call.value * stor4 / call.value == stor4
                                      call stor3 with:
                                         value call.value * stor4 / 100 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      invest[caller] += call.value
                                      time_stamp[caller] = block.timestamp
                              else:
                                  mem[128 len calldata.size] = call.data[0 len calldata.size]
                                  if mem[128 len 20] == caller:
                                      call stor3 with:
                                         value call.value * stor5 / 100 wei
                                           gas 2300 * is_zero(value) wei
                                  else:
                                      call caller with:
                                         value call.value * stor6 / 100 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      call mem[128 len 20] with:
                                         value call.value * stor5 / 100 wei
                                           gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  if not invest[caller]:
                                      count_investors++
                                  if call.value:
                                      require call.value
                                      require call.value * stor4 / call.value == stor4
                          else:
                              require invest[caller]
                              require 1500 * invest[caller] / invest[caller] == 1500
                              if not 1500 * invest[caller] / 10^6:
                                  time_stamp[caller] = block.timestamp
                                  call caller with:
                                       gas 2300 wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  if calldata.size <= 0:
                                      call stor3 with:
                                         value call.value * stor5 / 100 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      if not invest[caller]:
                                          count_investors++
                                          if call.value:
                                              require call.value
                                              require call.value * stor4 / call.value == stor4
                                          else:
                                              call stor3 with:
                                                   gas 2300 wei
                                      else:
                                          if call.value:
                                              require call.value
                                              require call.value * stor4 / call.value == stor4
                                          else:
                                              call stor3 with:
                                                   gas 2300 wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              invest[caller] += call.value
                                              time_stamp[caller] = block.timestamp
                                  else:
                                      mem[128 len calldata.size] = call.data[0 len calldata.size]
                                      if mem[128 len 20] == caller:
                                          call stor3 with:
                                             value call.value * stor5 / 100 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          if not invest[caller]:
                                              count_investors++
                                          if call.value:
                                              require call.value
                                              require call.value * stor4 / call.value == stor4
                                      else:
                                          call caller with:
                                             value call.value * stor6 / 100 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          call mem[128 len 20] with:
                                             value call.value * stor5 / 100 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          if invest[caller]:
                                              if call.value:
                                                  require call.value
                                          else:
                                              count_investors++
                                              if call.value:
                              else:
                                  require 1500 * invest[caller] / 10^6
                                  require 1500 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay / 1500 * invest[caller] / 10^6 == block.timestamp - time_stamp[caller] / payment_delay
                                  percentage[caller] += 1500 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay
                                  time_stamp[caller] = block.timestamp
                                  call caller with:
                                     value 1500 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  if calldata.size <= 0:
                                      call stor3 with:
                                         value call.value * stor5 / 100 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      if not invest[caller]:
                                          count_investors++
                                      if call.value:
                                          require call.value
                                          require call.value * stor4 / call.value == stor4
                                  else:
                                      mem[128 len calldata.size] = call.data[0 len calldata.size]
                                      if mem[128 len 20] == caller:
                                          call stor3 with:
                                             value call.value * stor5 / 100 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          if invest[caller]:
                                              if call.value:
                                                  require call.value
                                          else:
                                              count_investors++
                                              if call.value:
                                      else:
                                          call caller with:
                                             value call.value * stor6 / 100 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          call mem[128 len 20] with:
                                             value call.value * stor5 / 100 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          if not invest[caller]:
                                              count_investors++
                      else:
                          if eth.balance(this.address) < 200 * 10^18:
                              if eth.balance(this.address) < 100 * 10^18:
                                  if not invest[caller]:
                                      time_stamp[caller] = block.timestamp
                                      call caller with:
                                           gas 2300 wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      if calldata.size <= 0:
                                          call stor3 with:
                                             value call.value * stor5 / 100 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          if not invest[caller]:
                                              count_investors++
                                              if call.value:
                                                  require call.value
                                                  require call.value * stor4 / call.value == stor4
                                              else:
                                                  call stor3 with:
                                                       gas 2300 wei
                                          else:
                                              if call.value:
                                                  require call.value
                                                  require call.value * stor4 / call.value == stor4
                                              else:
                                                  call stor3 with:
                                                       gas 2300 wei
                                                  if not ext_call.success:
                                                      revert with ext_call.return_data[0 len return_data.size]
                                                  invest[caller] += call.value
                                                  time_stamp[caller] = block.timestamp
                                      else:
                                          mem[128 len calldata.size] = call.data[0 len calldata.size]
                                          if mem[128 len 20] == caller:
                                              call stor3 with:
                                                 value call.value * stor5 / 100 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              if not invest[caller]:
                                                  count_investors++
                                              if call.value:
                                                  require call.value
                                                  require call.value * stor4 / call.value == stor4
                                          else:
                                              call caller with:
                                                 value call.value * stor6 / 100 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              call mem[128 len 20] with:
                                                 value call.value * stor5 / 100 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              if invest[caller]:
                                                  if call.value:
                                                      require call.value
                                              else:
                                                  count_investors++
                                                  if call.value:
                                  else:
                                      require invest[caller]
                                      require 1250 * invest[caller] / invest[caller] == 1250
                                      if not 1250 * invest[caller] / 10^6:
                                          time_stamp[caller] = block.timestamp
                                          call caller with:
                                               gas 2300 wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          if calldata.size <= 0:
                                              call stor3 with:
                                                 value call.value * stor5 / 100 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              if not invest[caller]:
                                                  count_investors++
                                              if call.value:
                                                  require call.value
                                                  require call.value * stor4 / call.value == stor4
                                          else:
                                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                                              if mem[128 len 20] == caller:
                                                  call stor3 with:
                                                     value call.value * stor5 / 100 wei
                                                       gas 2300 * is_zero(value) wei
                                                  if not ext_call.success:
                                                      revert with ext_call.return_data[0 len return_data.size]
                                                  if invest[caller]:
                                                      if call.value:
                                                          require call.value
                                                  else:
                                                      count_investors++
                                                      if call.value:
                                              else:
                                                  call caller with:
                                                     value call.value * stor6 / 100 wei
                                                       gas 2300 * is_zero(value) wei
                                                  if not ext_call.success:
                                                      revert with ext_call.return_data[0 len return_data.size]
                                                  call mem[128 len 20] with:
                                                     value call.value * stor5 / 100 wei
                                                       gas 2300 * is_zero(value) wei
                                                  if not ext_call.success:
                                                      revert with ext_call.return_data[0 len return_data.size]
                                                  if not invest[caller]:
                                                      count_investors++
                                      else:
                                          require 1250 * invest[caller] / 10^6
                                          require 1250 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay / 1250 * invest[caller] / 10^6 == block.timestamp - time_stamp[caller] / payment_delay
                                          percentage[caller] += 1250 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay
                                          time_stamp[caller] = block.timestamp
                                          call caller with:
                                             value 1250 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          if calldata.size <= 0:
                                              call stor3 with:
                                                 value call.value * stor5 / 100 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              if not invest[caller]:
                                                  count_investors++
                                              if call.value:
                                                  require call.value
                                                  require call.value * stor4 / call.value == stor4
                                          else:
                                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                                              if mem[128 len 20] == caller:
                                                  call stor3 with:
                                                     value call.value * stor5 / 100 wei
                                                       gas 2300 * is_zero(value) wei
                                                  if not ext_call.success:
                                                      revert with ext_call.return_data[0 len return_data.size]
                                                  if not invest[caller]:
                                                      count_investors++
                                              else:
                                                  call caller with:
                                                     value call.value * stor6 / 100 wei
                                                       gas 2300 * is_zero(value) wei
                                                  if not ext_call.success:
                                                      revert with ext_call.return_data[0 len return_data.size]
                                                  call mem[128 len 20] with:
                                                     value call.value * stor5 / 100 wei
                                                       gas 2300 * is_zero(value) wei
                                                  if not ext_call.success:
                                                      revert with ext_call.return_data[0 len return_data.size]
                              else:
                                  if not invest[caller]:
                                      time_stamp[caller] = block.timestamp
                                      call caller with:
                                           gas 2300 wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      if calldata.size <= 0:
                                          call stor3 with:
                                             value call.value * stor5 / 100 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          if not invest[caller]:
                                              count_investors++
                                              if call.value:
                                                  require call.value
                                                  require call.value * stor4 / call.value == stor4
                                              else:
                                                  call stor3 with:
                                                       gas 2300 wei
                                          else:
                                              if call.value:
                                                  require call.value
                                                  require call.value * stor4 / call.value == stor4
                                              else:
                                                  call stor3 with:
                                                       gas 2300 wei
                                                  if not ext_call.success:
                                                      revert with ext_call.return_data[0 len return_data.size]
                                                  invest[caller] += call.value
                                                  time_stamp[caller] = block.timestamp
                                      else:
                                          mem[128 len calldata.size] = call.data[0 len calldata.size]
                                          if mem[128 len 20] == caller:
                                              call stor3 with:
                                                 value call.value * stor5 / 100 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              if not invest[caller]:
                                                  count_investors++
                                              if call.value:
                                                  require call.value
                                                  require call.value * stor4 / call.value == stor4
                                          else:
                                              call caller with:
                                                 value call.value * stor6 / 100 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              call mem[128 len 20] with:
                                                 value call.value * stor5 / 100 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              if invest[caller]:
                                                  if call.value:
                                                      require call.value
                                              else:
                                                  count_investors++
                                                  if call.value:
                                  else:
                                      require invest[caller]
                                      require 1333 * invest[caller] / invest[caller] == 1333
                                      if not 1333 * invest[caller] / 10^6:
                                          time_stamp[caller] = block.timestamp
                                          call caller with:
                                               gas 2300 wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          if calldata.size <= 0:
                                              call stor3 with:
                                                 value call.value * stor5 / 100 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              if not invest[caller]:
                                                  count_investors++
                                              if call.value:
                                                  require call.value
                                                  require call.value * stor4 / call.value == stor4
                                          else:
                                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                                              if mem[128 len 20] == caller:
                                                  call stor3 with:
                                                     value call.value * stor5 / 100 wei
                                                       gas 2300 * is_zero(value) wei
                                                  if not ext_call.success:
                                                      revert with ext_call.return_data[0 len return_data.size]
                                                  if invest[caller]:
                                                      if call.value:
                                                          require call.value
                                                  else:
                                                      count_investors++
                                                      if call.value:
                                              else:
                                                  call caller with:
                                                     value call.value * stor6 / 100 wei
                                                       gas 2300 * is_zero(value) wei
                                                  if not ext_call.success:
                                                      revert with ext_call.return_data[0 len return_data.size]
                                                  call mem[128 len 20] with:
                                                     value call.value * stor5 / 100 wei
                                                       gas 2300 * is_zero(value) wei
                                                  if not ext_call.success:
                                                      revert with ext_call.return_data[0 len return_data.size]
                                                  if not invest[caller]:
                                                      count_investors++
                                      else:
                                          require 1333 * invest[caller] / 10^6
                                          require 1333 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay / 1333 * invest[caller] / 10^6 == block.timestamp - time_stamp[caller] / payment_delay
                                          percentage[caller] += 1333 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay
                                          time_stamp[caller] = block.timestamp
                                          call caller with:
                                             value 1333 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          if calldata.size <= 0:
                                              call stor3 with:
                                                 value call.value * stor5 / 100 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              if not invest[caller]:
                                                  count_investors++
                                              if call.value:
                                                  require call.value
                                                  require call.value * stor4 / call.value == stor4
                                          else:
                                              mem[128 len calldata.size] = call.data[0 len calldata.size]
                                              if mem[128 len 20] == caller:
                                                  call stor3 with:
                                                     value call.value * stor5 / 100 wei
                                                       gas 2300 * is_zero(value) wei
                                                  if not ext_call.success:
                                                      revert with ext_call.return_data[0 len return_data.size]
                                                  if not invest[caller]:
                                                      count_investors++
                                              else:
                                                  call caller with:
                                                     value call.value * stor6 / 100 wei
                                                       gas 2300 * is_zero(value) wei
                                                  if not ext_call.success:
                                                      revert with ext_call.return_data[0 len return_data.size]
                                                  call mem[128 len 20] with:
                                                     value call.value * stor5 / 100 wei
                                                       gas 2300 * is_zero(value) wei
                                                  if not ext_call.success:
                                                      revert with ext_call.return_data[0 len return_data.size]
                          else:
                              if not invest[caller]:
                                  time_stamp[caller] = block.timestamp
                                  call caller with:
                                       gas 2300 wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  if calldata.size <= 0:
                                      call stor3 with:
                                         value call.value * stor5 / 100 wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      if invest[caller]:
                                          if call.value:
                                              require call.value
                                              require call.value * stor4 / call.value == stor4
                                              call stor3 with:
                                                 value call.value * stor4 / 100 wei
                                                   gas 2300 * is_zero(value) wei
                                          else:
                                              call stor3 with:
                                                   gas 2300 wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              invest[caller] += call.value
                                              time_stamp[caller] = block.timestamp
                                      else:
                                          count_investors++
                                          if call.value:
                                              require call.value
                                              require call.value * stor4 / call.value == stor4
                                          else:
                                              call stor3 with:
                                                   gas 2300 wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              invest[caller] += call.value
                                              time_stamp[caller] = block.timestamp
                                  else:
                                      mem[128 len calldata.size] = call.data[0 len calldata.size]
                                      if mem[128 len 20] == caller:
                                          call stor3 with:
                                             value call.value * stor5 / 100 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          if not invest[caller]:
                                              count_investors++
                                          if call.value:
                                              require call.value
                                              require call.value * stor4 / call.value == stor4
                                      else:
                                          call caller with:
                                             value call.value * stor6 / 100 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          call mem[128 len 20] with:
                                             value call.value * stor5 / 100 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          if invest[caller]:
                                              if call.value:
                                                  require call.value
                                                  require call.value * stor4 / call.value == stor4
                                          else:
                                              count_investors++
                                              if call.value:
                                                  require call.value
                              else:
                                  require invest[caller]
                                  require 1416 * invest[caller] / invest[caller] == 1416
                                  if not 1416 * invest[caller] / 10^6:
                                      time_stamp[caller] = block.timestamp
                                      call caller with:
                                           gas 2300 wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      if calldata.size <= 0:
                                          call stor3 with:
                                             value call.value * stor5 / 100 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          if invest[caller]:
                                              if call.value:
                                                  require call.value
                                                  require call.value * stor4 / call.value == stor4
                                              else:
                                                  call stor3 with:
                                                       gas 2300 wei
                                          else:
                                              count_investors++
                                              if call.value:
                                                  require call.value
                                                  require call.value * stor4 / call.value == stor4
                                      else:
                                          mem[128 len calldata.size] = call.data[0 len calldata.size]
                                          if mem[128 len 20] == caller:
                                              call stor3 with:
                                                 value call.value * stor5 / 100 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              if invest[caller]:
                                                  if call.value:
                                                      require call.value
                                                      require call.value * stor4 / call.value == stor4
                                              else:
                                                  count_investors++
                                                  if call.value:
                                                      require call.value
                                          else:
                                              call caller with:
                                                 value call.value * stor6 / 100 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              call mem[128 len 20] with:
                                                 value call.value * stor5 / 100 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              if invest[caller]:
                                                  if call.value:
                                              else:
                                                  count_investors++
                                  else:
                                      require 1416 * invest[caller] / 10^6
                                      require 1416 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay / 1416 * invest[caller] / 10^6 == block.timestamp - time_stamp[caller] / payment_delay
                                      percentage[caller] += 1416 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay
                                      time_stamp[caller] = block.timestamp
                                      call caller with:
                                         value 1416 * invest[caller] / 10^6 * block.timestamp - time_stamp[caller] / payment_delay wei
                                           gas 2300 * is_zero(value) wei
                                      if not ext_call.success:
                                          revert with ext_call.return_data[0 len return_data.size]
                                      if calldata.size <= 0:
                                          call stor3 with:
                                             value call.value * stor5 / 100 wei
                                               gas 2300 * is_zero(value) wei
                                          if not ext_call.success:
                                              revert with ext_call.return_data[0 len return_data.size]
                                          if not invest[caller]:
                                              count_investors++
                                          if call.value:
                                              require call.value
                                              require call.value * stor4 / call.value == stor4
                                      else:
                                          mem[128 len calldata.size] = call.data[0 len calldata.size]
                                          if mem[128 len 20] == caller:
                                              call stor3 with:
                                                 value call.value * stor5 / 100 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              if invest[caller]:
                                                  if call.value:
                                              else:
                                                  count_investors++
                                          else:
                                              call caller with:
                                                 value call.value * stor6 / 100 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              call mem[128 len 20] with:
                                                 value call.value * stor5 / 100 wei
                                                   gas 2300 * is_zero(value) wei
                                              if not ext_call.success:
                                                  revert with ext_call.return_data[0 len return_data.size]
                                              if not invest[caller]:
                                                  count_investors++
  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)


