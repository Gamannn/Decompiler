# Palkeoramix decompiler. 

const name = 'URA market coin'
const dividendsCosts = 10
const limiter = 15 * 10^18
const contracBalance = eth.balance(this.address)
const day = 6000
const symbol = 'URA'
const forReferralCosts = 2
const forWithdrawCosts = 3
const advertisingCosts = 5

def storage:
  totalSupply is uint256 at storage 0
  tokensOwner is mapping of uint256 at storage 1
  dividendes is uint256 at storage 2
  stor3 is mapping of uint256 at storage 3

def totalSupply(): # not payable
  return totalSupply

def tokensOwner(): # not payable
  return tokensOwner[caller]

def dividendes(): # not payable
  return dividendes

def balanceOf(address account): # not payable
  require calldata.size - 4 >= 32
  return tokensOwner[address(account)]

#
#  Regular functions
#

def tokenPrice(): # not payable
  if not totalSupply:
      return 10 * 10^6
  if not eth.balance(this.address):
      return 10 * 10^6
  require totalSupply > 0
  require totalSupply
  if not eth.balance(this.address) / totalSupply:
      return 0
  require 4 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 4
  return (4 * eth.balance(this.address) / totalSupply / 3)

def dividendesOf(address _owner): # not payable
  require calldata.size - 4 >= 32
  if not tokensOwner[address(_owner)]:
      return 0
  require 10 * 10^18 * tokensOwner[address(_owner)] / tokensOwner[address(_owner)] == 10 * 10^18
  if not 10 * 10^18 * tokensOwner[address(_owner)]:
      if dividendes:
          require not 0 / dividendes
          return 0
      else:
          return 0
  if not stor3[caller]:
      if 10 * 10^18 * tokensOwner[address(_owner)]:
          require not 0 / 10 * 10^18 * tokensOwner[address(_owner)]
      require totalSupply > 0
      require totalSupply
      if not dividendes:
          return 0
      require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
      return (0 / totalSupply * dividendes / 100 / 10 * 10^18)
  require stor3[caller] <= block.number
  if not 10 * 10^18 * tokensOwner[address(_owner)]:
      require totalSupply > 0
      require totalSupply
      if not dividendes:
          return 0
      require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
      return (0 / totalSupply * dividendes / 100 / 10 * 10^18)
  if block.number - stor3[caller] / 6000 <= 100:
      require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[address(_owner)] / 10 * 10^18 * tokensOwner[address(_owner)] == block.number - stor3[caller] / 6000
      require totalSupply > 0
      require totalSupply
      if not dividendes:
          return 0
      require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[address(_owner)] / totalSupply * dividendes / dividendes == 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[address(_owner)] / totalSupply
      return (10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[address(_owner)] / totalSupply * dividendes / 100 / 10 * 10^18)
  require 1000 * 10^18 * tokensOwner[address(_owner)] / 10 * 10^18 * tokensOwner[address(_owner)] == 100
  require totalSupply > 0
  require totalSupply
  if not dividendes:
      return 0
  require 1000 * 10^18 * tokensOwner[address(_owner)] / totalSupply * dividendes / dividendes == 1000 * 10^18 * tokensOwner[address(_owner)] / totalSupply
  return (1000 * 10^18 * tokensOwner[address(_owner)] / totalSupply * dividendes / 100 / 10 * 10^18)

def withdrawDividendes() payable: 
  if ext_code.size(caller):
      revert with 0, 32, 32, 0xfe74686520636f6e74726163742063616e206e6f7420686f6c6420746f6b656e
  if tokensOwner[caller] <= 0:
      revert with 0, 'cannot pass 0 value'
  if stor3[caller] <= 0:
      revert with 0x8c379a000000000000000000000000000000000000000000000000000000000, 
                  32,
                  34,
                  0x68746f207769746864726177206469766964656e64732c20706c6561736520776169,
                  mem[198 len 30]
  if not tokensOwner[caller]:
      revert with 0, 'dividendes amount > 0'
  require 10 * 10^18 * tokensOwner[caller] / tokensOwner[caller] == 10 * 10^18
  if not 10 * 10^18 * tokensOwner[caller]:
      if dividendes:
          require not 0 / dividendes
      revert with 0, 'dividendes amount > 0'
  if not stor3[caller]:
      if 10 * 10^18 * tokensOwner[caller]:
          require not 0 / 10 * 10^18 * tokensOwner[caller]
      require totalSupply > 0
      require totalSupply
      if not dividendes:
          revert with 0, 'dividendes amount > 0'
      require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
      if 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= 0:
          revert with 0, 'dividendes amount > 0'
      stor3[caller] = block.number
      require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= dividendes
      dividendes -= 0 / totalSupply * dividendes / 100 / 10 * 10^18
      call caller with:
         value 0 / totalSupply * dividendes / 100 / 10 * 10^18 wei
           gas 2300 * is_zero(value) wei
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      log WithdrawDividendes(
            address customerAddress=(0 / totalSupply * dividendes / 100 / 10 * 10^18),
            uint256 dividendesAmount=caller)
  else:
      require stor3[caller] <= block.number
      if block.number - stor3[caller] / 6000 <= 100:
          if not 10 * 10^18 * tokensOwner[caller]:
              require totalSupply > 0
              require totalSupply
              if not dividendes:
                  revert with 0, 'dividendes amount > 0'
              require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
              if 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= 0:
                  revert with 0, 'dividendes amount > 0'
              stor3[caller] = block.number
              require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= dividendes
              dividendes -= 0 / totalSupply * dividendes / 100 / 10 * 10^18
              call caller with:
                 value 0 / totalSupply * dividendes / 100 / 10 * 10^18 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log WithdrawDividendes(
                    address customerAddress=(0 / totalSupply * dividendes / 100 / 10 * 10^18),
                    uint256 dividendesAmount=caller)
          else:
              require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == block.number - stor3[caller] / 6000
              require totalSupply > 0
              require totalSupply
              if not dividendes:
                  revert with 0, 'dividendes amount > 0'
              require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply
              if 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 <= 0:
                  revert with 0, 'dividendes amount > 0'
              stor3[caller] = block.number
              require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 <= dividendes
              dividendes -= 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
              call caller with:
                 value 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log WithdrawDividendes(
                    address customerAddress=(10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18),
                    uint256 dividendesAmount=caller)
      else:
          if not 10 * 10^18 * tokensOwner[caller]:
              require totalSupply > 0
              require totalSupply
              if not dividendes:
                  revert with 0, 'dividendes amount > 0'
              require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
              if 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= 0:
                  revert with 0, 'dividendes amount > 0'
              stor3[caller] = block.number
              require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= dividendes
              dividendes -= 0 / totalSupply * dividendes / 100 / 10 * 10^18
              call caller with:
                 value 0 / totalSupply * dividendes / 100 / 10 * 10^18 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log WithdrawDividendes(
                    address customerAddress=(0 / totalSupply * dividendes / 100 / 10 * 10^18),
                    uint256 dividendesAmount=caller)
          else:
              require 1000 * 10^18 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == 100
              require totalSupply > 0
              require totalSupply
              if not dividendes:
                  revert with 0, 'dividendes amount > 0'
              require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 1000 * 10^18 * tokensOwner[caller] / totalSupply
              if 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 <= 0:
                  revert with 0, 'dividendes amount > 0'
              stor3[caller] = block.number
              require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 <= dividendes
              dividendes -= 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
              call caller with:
                 value 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log WithdrawDividendes(
                    address customerAddress=(1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18),
                    uint256 dividendesAmount=caller)
  return 1

def _fallback(?) payable: # default function
  if ext_code.size(caller):
      revert with 0, 32, 32, 0xfe74686520636f6e74726163742063616e206e6f7420686f6c6420746f6b656e
  mem[128 len calldata.size] = call.data[0 len calldata.size]
  mem[calldata.size + 128] = 0
  if call.value > 15 * 10^18:
      require 15 * 10^18 <= call.value
      if not totalSupply:
          if tokensOwner[caller]:
              require 10 * 10^18 * tokensOwner[caller] / tokensOwner[caller] == 10 * 10^18
              if not 10 * 10^18 * tokensOwner[caller]:
                  if dividendes:
                      require not 0 / dividendes
              else:
                  if not stor3[caller]:
                      if 10 * 10^18 * tokensOwner[caller]:
                          require not 0 / 10 * 10^18 * tokensOwner[caller]
                      require totalSupply > 0
                      require totalSupply
                      if dividendes:
                          require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                  else:
                      require stor3[caller] <= block.number
                      if block.number - stor3[caller] / 6000 <= 100:
                          if not 10 * 10^18 * tokensOwner[caller]:
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                          else:
                              require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == block.number - stor3[caller] / 6000
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply
                      else:
                          if not 10 * 10^18 * tokensOwner[caller]:
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                          else:
                              require 1000 * 10^18 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == 100
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 1000 * 10^18 * tokensOwner[caller] / totalSupply
      else:
          if not eth.balance(this.address):
              if tokensOwner[caller]:
                  require 10 * 10^18 * tokensOwner[caller] / tokensOwner[caller] == 10 * 10^18
                  if not 10 * 10^18 * tokensOwner[caller]:
                      if dividendes:
                          require not 0 / dividendes
                  else:
                      if not stor3[caller]:
                          if 10 * 10^18 * tokensOwner[caller]:
                              require not 0 / 10 * 10^18 * tokensOwner[caller]
                          require totalSupply > 0
                          require totalSupply
                          if dividendes:
                              require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                      else:
                          require stor3[caller] <= block.number
                          if block.number - stor3[caller] / 6000 <= 100:
                              if not 10 * 10^18 * tokensOwner[caller]:
                                  require totalSupply > 0
                                  require totalSupply
                                  if dividendes:
                                      require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                              else:
                                  require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == block.number - stor3[caller] / 6000
                                  require totalSupply > 0
                                  require totalSupply
                                  if dividendes:
                                      require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply
                          else:
                              if not 10 * 10^18 * tokensOwner[caller]:
                                  require totalSupply > 0
                                  require totalSupply
                                  if dividendes:
                                      require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                              else:
                                  require 1000 * 10^18 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == 100
                                  require totalSupply > 0
                                  require totalSupply
                                  if dividendes:
                                      require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 1000 * 10^18 * tokensOwner[caller] / totalSupply
          else:
              require totalSupply > 0
              require totalSupply
              if not eth.balance(this.address) / totalSupply:
                  if tokensOwner[caller]:
                      require 10 * 10^18 * tokensOwner[caller] / tokensOwner[caller] == 10 * 10^18
                      if not 10 * 10^18 * tokensOwner[caller]:
                          if dividendes:
                              require not 0 / dividendes
                      else:
                          if stor3[caller]:
                              require stor3[caller] <= block.number
                              if block.number - stor3[caller] / 6000 <= 100:
                                  if 10 * 10^18 * tokensOwner[caller]:
                                      require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == block.number - stor3[caller] / 6000
                              else:
                                  if 10 * 10^18 * tokensOwner[caller]:
                                      require 1000 * 10^18 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == 100
                              require totalSupply > 0
                              require totalSupply
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if 10 * 10^18 * tokensOwner[caller]:
                              require not 0 / 10 * 10^18 * tokensOwner[caller]
                          require totalSupply > 0
                          require totalSupply
                          if dividendes:
                              require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
              else:
                  require 4 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 4
                  if tokensOwner[caller]:
                      require 10 * 10^18 * tokensOwner[caller] / tokensOwner[caller] == 10 * 10^18
                      if not 10 * 10^18 * tokensOwner[caller]:
                          if dividendes:
                              require not 0 / dividendes
                      else:
                          if stor3[caller]:
                              require stor3[caller] <= block.number
                              if block.number - stor3[caller] / 6000 <= 100:
                                  if 10 * 10^18 * tokensOwner[caller]:
                                      require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == block.number - stor3[caller] / 6000
                                  require totalSupply > 0
                                  require totalSupply
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              if not 10 * 10^18 * tokensOwner[caller]:
                                  require totalSupply > 0
                                  require totalSupply
                                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                              require 1000 * 10^18 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == 100
                              require totalSupply > 0
                          else:
                              if 10 * 10^18 * tokensOwner[caller]:
                                  require not 0 / 10 * 10^18 * tokensOwner[caller]
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
  else:
      if not totalSupply:
          if not tokensOwner[caller]:
              if not call.value:
                  if not call.value:
                      if not mem[128 len 20]:
                          require 0 <= call.value
                          if call.value < 10 * 10^6:
                              revert with 0, 
                                          32,
                                          33,
                                          0x7374686520616d6f756e74206f66206574686572206973206e6f7420656e6f7567,
                                          mem[ceil32(calldata.size) + 229 len 31]
                          if call.value / 10 * 10^6 <= 0:
                              revert with 0, 'you can not buy 0 tokens'
                          if call.value / 10 * 10^6:
                              require 10 * 10^6 * call.value / 10 * 10^6 / call.value / 10 * 10^6 == 10 * 10^6
                      else:
                          if not call.value:
                              require 0 <= call.value
                          else:
                              require 2 * call.value / call.value == 2
                              require 2 * call.value / 100 <= 0
                              require 0 <= call.value
                              require -2 * call.value / 100 <= call.value
                              require 2 * call.value / 100 <= call.value + (2 * call.value / 100)
                  else:
                      require 10 * call.value / call.value == 10
                      if not mem[128 len 20]:
                          require 10 * call.value / 100 <= call.value
                          require 0 <= call.value - (10 * call.value / 100)
                          if call.value - (10 * call.value / 100) < 10 * 10^6:
                              revert with 0, 
                                          32,
                                          33,
                                          0x7374686520616d6f756e74206f66206574686572206973206e6f7420656e6f7567,
                                          mem[ceil32(calldata.size) + 229 len 31]
                          if call.value - (10 * call.value / 100) / 10 * 10^6 <= 0:
                              revert with 0, 'you can not buy 0 tokens'
                          if call.value - (10 * call.value / 100) / 10 * 10^6:
                      else:
                          if not call.value:
                              require 10 * call.value / 100 <= call.value
                              require 0 <= call.value - (10 * call.value / 100)
                          else:
                              require 2 * call.value / call.value == 2
                              require 2 * call.value / 100 <= 0
                              require 10 * call.value / 100 <= call.value
                              require -2 * call.value / 100 <= call.value - (10 * call.value / 100)
              else:
                  require 5 * call.value / call.value == 5
                  if call.value:
                      require 10 * call.value / call.value == 10
                      if mem[128 len 20]:
                          if call.value:
                              require 2 * call.value / call.value == 2
                              require 2 * call.value / 100 <= 5 * call.value / 100
                              require 10 * call.value / 100 <= call.value
                              require (5 * call.value / 100) - (2 * call.value / 100) <= call.value - (10 * call.value / 100)
                          else:
                              require 0 <= 5 * call.value / 100
                              require 10 * call.value / 100 <= call.value
                              require 5 * call.value / 100 <= call.value - (10 * call.value / 100)
                      else:
                          require 10 * call.value / 100 <= call.value
                          require 5 * call.value / 100 <= call.value - (10 * call.value / 100)
                          require 0 <= call.value - (10 * call.value / 100) - (5 * call.value / 100)
                          if call.value - (10 * call.value / 100) - (5 * call.value / 100) < 10 * 10^6:
                              revert with 0, 
                                          32,
                                          33,
                                          0x7374686520616d6f756e74206f66206574686572206973206e6f7420656e6f7567,
                                          mem[ceil32(calldata.size) + 229 len 31]
                          if call.value - (10 * call.value / 100) - (5 * call.value / 100) / 10 * 10^6 <= 0:
                              revert with 0, 'you can not buy 0 tokens'
                  else:
                      if mem[128 len 20]:
                          if not call.value:
                              require 0 <= 5 * call.value / 100
                              require 0 <= call.value
                              require 5 * call.value / 100 <= call.value
                              require 0 <= call.value - (5 * call.value / 100)
                          else:
                              require 2 * call.value / call.value == 2
                              require 2 * call.value / 100 <= 5 * call.value / 100
                              require 0 <= call.value
                              require (5 * call.value / 100) - (2 * call.value / 100) <= call.value
                      else:
                          require 0 <= call.value
                          require 5 * call.value / 100 <= call.value
                          require 0 <= call.value - (5 * call.value / 100)
                          if call.value - (5 * call.value / 100) < 10 * 10^6:
                              revert with 0, 
                                          32,
                                          33,
                                          0x7374686520616d6f756e74206f66206574686572206973206e6f7420656e6f7567,
                                          mem[ceil32(calldata.size) + 229 len 31]
                          if call.value - (5 * call.value / 100) / 10 * 10^6 <= 0:
                              revert with 0, 'you can not buy 0 tokens'
                          if call.value - (5 * call.value / 100) / 10 * 10^6:
          else:
              require 10 * 10^18 * tokensOwner[caller] / tokensOwner[caller] == 10 * 10^18
              if not 10 * 10^18 * tokensOwner[caller]:
                  if not dividendes:
                      if call.value:
                          require 5 * call.value / call.value == 5
                          if call.value:
                              require 10 * call.value / call.value == 10
                              if not mem[128 len 20]:
                                  require 10 * call.value / 100 <= call.value
                              else:
                          else:
                              if not mem[128 len 20]:
                                  require 0 <= call.value
                              else:
                                  if call.value:
                      else:
                          if not call.value:
                              if not mem[128 len 20]:
                                  require 0 <= call.value
                              else:
                                  if call.value:
                                      require 2 * call.value / call.value == 2
                          else:
                              require 10 * call.value / call.value == 10
                              if not mem[128 len 20]:
                                  require 10 * call.value / 100 <= call.value
                              else:
                                  if call.value:
                  else:
                      require not 0 / dividendes
                      if not call.value:
                          if call.value:
                              require 10 * call.value / call.value == 10
                              if not mem[128 len 20]:
                                  require 10 * call.value / 100 <= call.value
                              else:
                          else:
                              if not mem[128 len 20]:
                                  require 0 <= call.value
                              else:
                                  if call.value:
                      else:
                          require 5 * call.value / call.value == 5
                          if not call.value:
                              if not mem[128 len 20]:
                                  require 0 <= call.value
                              else:
                          else:
                              require 10 * call.value / call.value == 10
                              if mem[128 len 20]:
              else:
                  if not stor3[caller]:
                      if not 10 * 10^18 * tokensOwner[caller]:
                          require totalSupply > 0
                          require totalSupply
                          if dividendes:
                              require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                              if call.value:
                                  require 5 * call.value / call.value == 5
                              else:
                          else:
                              if call.value:
                                  require 5 * call.value / call.value == 5
                      else:
                          require not 0 / 10 * 10^18 * tokensOwner[caller]
                          require totalSupply > 0
                          require totalSupply
                          if not dividendes:
                              if call.value:
                                  require 5 * call.value / call.value == 5
                              else:
                          else:
                              require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                              if call.value:
                                  require 5 * call.value / call.value == 5
                  else:
                      require stor3[caller] <= block.number
                      if block.number - stor3[caller] / 6000 <= 100:
                          if 10 * 10^18 * tokensOwner[caller]:
                              require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == block.number - stor3[caller] / 6000
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply
                              else:
                                  if call.value:
                          else:
                              require totalSupply > 0
                              require totalSupply
                              if not dividendes:
                                  if call.value:
                                      require 5 * call.value / call.value == 5
                              else:
                                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                                  if call.value:
                      else:
                          if not 10 * 10^18 * tokensOwner[caller]:
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                              else:
                                  if call.value:
                          else:
                              require 1000 * 10^18 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == 100
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 1000 * 10^18 * tokensOwner[caller] / totalSupply
      else:
          if not eth.balance(this.address):
              if not tokensOwner[caller]:
                  if not call.value:
                      if call.value:
                          require 10 * call.value / call.value == 10
                          if not mem[128 len 20]:
                              require 10 * call.value / 100 <= call.value
                              require 0 <= call.value - (10 * call.value / 100)
                              if call.value - (10 * call.value / 100) < 10 * 10^6:
                                  revert with 0, 
                                              32,
                                              33,
                                              0x7374686520616d6f756e74206f66206574686572206973206e6f7420656e6f7567,
                                              mem[ceil32(calldata.size) + 229 len 31]
                              if call.value - (10 * call.value / 100) / 10 * 10^6 <= 0:
                                  revert with 0, 'you can not buy 0 tokens'
                          else:
                              if not call.value:
                                  require 10 * call.value / 100 <= call.value
                                  require 0 <= call.value - (10 * call.value / 100)
                              else:
                                  require 2 * call.value / call.value == 2
                                  require 2 * call.value / 100 <= 0
                                  require 10 * call.value / 100 <= call.value
                                  require -2 * call.value / 100 <= call.value - (10 * call.value / 100)
                      else:
                          if not mem[128 len 20]:
                              require 0 <= call.value
                              if call.value < 10 * 10^6:
                                  revert with 0, 
                                              32,
                                              33,
                                              0x7374686520616d6f756e74206f66206574686572206973206e6f7420656e6f7567,
                                              mem[ceil32(calldata.size) + 229 len 31]
                              if call.value / 10 * 10^6 <= 0:
                                  revert with 0, 'you can not buy 0 tokens'
                              if call.value / 10 * 10^6:
                          else:
                              if not call.value:
                                  require 0 <= call.value
                              else:
                                  require 2 * call.value / call.value == 2
                                  require 2 * call.value / 100 <= 0
                                  require 0 <= call.value
                                  require -2 * call.value / 100 <= call.value
                  else:
                      require 5 * call.value / call.value == 5
                      if not call.value:
                          if mem[128 len 20]:
                              if call.value:
                                  require 2 * call.value / call.value == 2
                                  require 2 * call.value / 100 <= 5 * call.value / 100
                                  require 0 <= call.value
                                  require (5 * call.value / 100) - (2 * call.value / 100) <= call.value
                              else:
                                  require 0 <= 5 * call.value / 100
                                  require 0 <= call.value
                                  require 5 * call.value / 100 <= call.value
                          else:
                              require 0 <= call.value
                              require 5 * call.value / 100 <= call.value
                              require 0 <= call.value - (5 * call.value / 100)
                              if call.value - (5 * call.value / 100) < 10 * 10^6:
                                  revert with 0, 
                                              32,
                                              33,
                                              0x7374686520616d6f756e74206f66206574686572206973206e6f7420656e6f7567,
                                              mem[ceil32(calldata.size) + 229 len 31]
                              if call.value - (5 * call.value / 100) / 10 * 10^6 <= 0:
                                  revert with 0, 'you can not buy 0 tokens'
                      else:
                          require 10 * call.value / call.value == 10
                          if mem[128 len 20]:
                              if not call.value:
                                  require 0 <= 5 * call.value / 100
                                  require 10 * call.value / 100 <= call.value
                                  require 5 * call.value / 100 <= call.value - (10 * call.value / 100)
                              else:
                                  require 2 * call.value / call.value == 2
                                  require 2 * call.value / 100 <= 5 * call.value / 100
                                  require 10 * call.value / 100 <= call.value
                                  require (5 * call.value / 100) - (2 * call.value / 100) <= call.value - (10 * call.value / 100)
                          else:
                              require 10 * call.value / 100 <= call.value
                              require 5 * call.value / 100 <= call.value - (10 * call.value / 100)
                              require 0 <= call.value - (10 * call.value / 100) - (5 * call.value / 100)
                              if call.value - (10 * call.value / 100) - (5 * call.value / 100) < 10 * 10^6:
                                  revert with 0, 
                                              32,
                                              33,
                                              0x7374686520616d6f756e74206f66206574686572206973206e6f7420656e6f7567,
                                              mem[ceil32(calldata.size) + 229 len 31]
                              if call.value - (10 * call.value / 100) - (5 * call.value / 100) / 10 * 10^6 <= 0:
                                  revert with 0, 'you can not buy 0 tokens'
              else:
                  require 10 * 10^18 * tokensOwner[caller] / tokensOwner[caller] == 10 * 10^18
                  if not 10 * 10^18 * tokensOwner[caller]:
                      if dividendes:
                          require not 0 / dividendes
                          if call.value:
                              require 5 * call.value / call.value == 5
                              if call.value:
                                  require 10 * call.value / call.value == 10
                              else:
                                  if mem[128 len 20]:
                          else:
                              if not call.value:
                                  if not mem[128 len 20]:
                                      require 0 <= call.value
                                  else:
                              else:
                                  require 10 * call.value / call.value == 10
                                  if mem[128 len 20]:
                      else:
                          if not call.value:
                              if call.value:
                                  require 10 * call.value / call.value == 10
                                  if not mem[128 len 20]:
                                      require 10 * call.value / 100 <= call.value
                                  else:
                              else:
                                  if not mem[128 len 20]:
                                      require 0 <= call.value
                                  else:
                                      if call.value:
                          else:
                              require 5 * call.value / call.value == 5
                              if not call.value:
                                  if not mem[128 len 20]:
                                      require 0 <= call.value
                                  else:
                              else:
                                  require 10 * call.value / call.value == 10
                                  if mem[128 len 20]:
                  else:
                      if not stor3[caller]:
                          if not 10 * 10^18 * tokensOwner[caller]:
                              require totalSupply > 0
                              require totalSupply
                              if not dividendes:
                                  if call.value:
                                      require 5 * call.value / call.value == 5
                                  else:
                              else:
                                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                                  if call.value:
                                      require 5 * call.value / call.value == 5
                          else:
                              require not 0 / 10 * 10^18 * tokensOwner[caller]
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                              if call.value:
                                  require 5 * call.value / call.value == 5
                      else:
                          require stor3[caller] <= block.number
                          if block.number - stor3[caller] / 6000 > 100:
                              if 10 * 10^18 * tokensOwner[caller]:
                                  require 1000 * 10^18 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == 100
                                  require totalSupply > 0
                                  require totalSupply
                                  if dividendes:
                                      require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 1000 * 10^18 * tokensOwner[caller] / totalSupply
                                  else:
                              else:
                                  require totalSupply > 0
                                  require totalSupply
                                  if dividendes:
                                      require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                          else:
                              if not 10 * 10^18 * tokensOwner[caller]:
                                  require totalSupply > 0
                                  require totalSupply
                                  if dividendes:
                                      require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                                  else:
                                      if call.value:
                              else:
                                  require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == block.number - stor3[caller] / 6000
                                  require totalSupply > 0
                                  require totalSupply
                                  if dividendes:
                                      require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply
          else:
              require totalSupply > 0
              require totalSupply
              if not eth.balance(this.address) / totalSupply:
                  if not tokensOwner[caller]:
                      if not call.value:
                          if not call.value:
                              if not mem[128 len 20]:
                                  require 0 <= call.value
                              else:
                                  if call.value:
                                      require 2 * call.value / call.value == 2
                                      require 2 * call.value / 100 <= 0
                          else:
                              require 10 * call.value / call.value == 10
                              if not mem[128 len 20]:
                                  require 10 * call.value / 100 <= call.value
                                  require 0 <= call.value - (10 * call.value / 100)
                              else:
                                  if call.value:
                                      require 2 * call.value / call.value == 2
                      else:
                          require 5 * call.value / call.value == 5
                          if not call.value:
                              if not mem[128 len 20]:
                                  require 0 <= call.value
                                  require 5 * call.value / 100 <= call.value
                                  require 0 <= call.value - (5 * call.value / 100)
                              else:
                                  if not call.value:
                                      require 0 <= 5 * call.value / 100
                                  else:
                                      require 2 * call.value / call.value == 2
                          else:
                              require 10 * call.value / call.value == 10
                              if mem[128 len 20]:
                                  if call.value:
                                      require 2 * call.value / call.value == 2
                                  else:
                              else:
                                  require 10 * call.value / 100 <= call.value
                                  require 5 * call.value / 100 <= call.value - (10 * call.value / 100)
                  else:
                      require 10 * 10^18 * tokensOwner[caller] / tokensOwner[caller] == 10 * 10^18
                      if not 10 * 10^18 * tokensOwner[caller]:
                          if not dividendes:
                              if call.value:
                                  require 5 * call.value / call.value == 5
                              else:
                          else:
                              require not 0 / dividendes
                              if call.value:
                                  require 5 * call.value / call.value == 5
                      else:
                          if not stor3[caller]:
                              if 10 * 10^18 * tokensOwner[caller]:
                                  require not 0 / 10 * 10^18 * tokensOwner[caller]
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                          else:
                              require stor3[caller] <= block.number
                              if block.number - stor3[caller] / 6000 <= 100:
                                  if not 10 * 10^18 * tokensOwner[caller]:
                                      require totalSupply > 0
                                      require totalSupply
                                      if dividendes:
                                          require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                                  else:
                                      require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == block.number - stor3[caller] / 6000
                                      require totalSupply > 0
                                      require totalSupply
                                      if dividendes:
                                          require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply
                              else:
                                  if not 10 * 10^18 * tokensOwner[caller]:
                                      require totalSupply > 0
                                      require totalSupply
                                      if dividendes:
                                          require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                                  else:
                                      require 1000 * 10^18 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == 100
                                      require totalSupply > 0
                                      require totalSupply
                                      if dividendes:
              else:
                  require 4 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 4
                  if not tokensOwner[caller]:
                      if not call.value:
                          if call.value:
                              require 10 * call.value / call.value == 10
                              if not mem[128 len 20]:
                                  require 10 * call.value / 100 <= call.value
                                  require 0 <= call.value - (10 * call.value / 100)
                              else:
                                  if call.value:
                                      require 2 * call.value / call.value == 2
                          else:
                              if not mem[128 len 20]:
                                  require 0 <= call.value
                              else:
                                  if call.value:
                                      require 2 * call.value / call.value == 2
                      else:
                          require 5 * call.value / call.value == 5
                          if call.value:
                              require 10 * call.value / call.value == 10
                              if not mem[128 len 20]:
                                  require 10 * call.value / 100 <= call.value
                                  require 5 * call.value / 100 <= call.value - (10 * call.value / 100)
                              else:
                                  if call.value:
                                      require 2 * call.value / call.value == 2
                          else:
                              if mem[128 len 20]:
                                  if call.value:
                                      require 2 * call.value / call.value == 2
                                  else:
                              else:
                                  require 0 <= call.value
                                  require 5 * call.value / 100 <= call.value
                  else:
                      require 10 * 10^18 * tokensOwner[caller] / tokensOwner[caller] == 10 * 10^18
                      if not 10 * 10^18 * tokensOwner[caller]:
                          if dividendes:
                              require not 0 / dividendes
                          if call.value:
                              require 5 * call.value / call.value == 5
                      else:
                          if not stor3[caller]:
                              if 10 * 10^18 * tokensOwner[caller]:
                                  require not 0 / 10 * 10^18 * tokensOwner[caller]
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                          else:
                              require stor3[caller] <= block.number
                              if block.number - stor3[caller] / 6000 > 100:
                                  if 10 * 10^18 * tokensOwner[caller]:
                                      require 1000 * 10^18 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == 100
                                      require totalSupply > 0
                                      require totalSupply
                                  else:
                                      require totalSupply > 0
                                      require totalSupply
                                      if dividendes:
                              else:
                                  if not 10 * 10^18 * tokensOwner[caller]:
                                      require totalSupply > 0
                                      require totalSupply
                                      if dividendes:
                                          require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                                  else:
                                      require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == block.number - stor3[caller] / 6000
                                      require totalSupply > 0
                                      require totalSupply
                                      if dividendes:
  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)

def reinvest() payable: 
  if ext_code.size(caller):
      revert with 0, 32, 32, 0xfe74686520636f6e74726163742063616e206e6f7420686f6c6420746f6b656e
  if not tokensOwner[caller]:
      if not totalSupply:
          revert with 0, 'not enough dividends'
      if not eth.balance(this.address):
          revert with 0, 'not enough dividends'
      require totalSupply > 0
      require totalSupply
      require eth.balance(this.address) / totalSupply
      require 4 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 4
      if 0 < 4 * eth.balance(this.address) / totalSupply / 3:
          revert with 0, 'not enough dividends'
      require 4 * eth.balance(this.address) / totalSupply / 3 > 0
      require 4 * eth.balance(this.address) / totalSupply / 3
      if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
          revert with 0, 'you can not buy 0 tokens'
      if not 0 / 4 * eth.balance(this.address) / totalSupply / 3:
          if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
              revert with 0, 'tokens amount not zero'
          require 0 <= dividendes
      else:
          require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 / 0 / 4 * eth.balance(this.address) / totalSupply / 3 == 4 * eth.balance(this.address) / totalSupply / 3
          require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0
          if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
              revert with 0, 'tokens amount not zero'
          require -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0
          require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= dividendes
          dividendes += -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3
      require (0 / 4 * eth.balance(this.address) / totalSupply / 3) + tokensOwner[caller] >= tokensOwner[caller]
      tokensOwner[caller] += 0 / 4 * eth.balance(this.address) / totalSupply / 3
      require (0 / 4 * eth.balance(this.address) / totalSupply / 3) + totalSupply >= totalSupply
      totalSupply += 0 / 4 * eth.balance(this.address) / totalSupply / 3
      stor3[caller] = block.number
      log Transfer(
            address from=(0 / 4 * eth.balance(this.address) / totalSupply / 3),
            address to=0,
            uint256 value=caller)
  else:
      require 10 * 10^18 * tokensOwner[caller] / tokensOwner[caller] == 10 * 10^18
      if not 10 * 10^18 * tokensOwner[caller]:
          if dividendes:
              require not 0 / dividendes
          if not totalSupply:
              revert with 0, 'not enough dividends'
          if not eth.balance(this.address):
              revert with 0, 'not enough dividends'
          require totalSupply > 0
          require totalSupply
          require eth.balance(this.address) / totalSupply
          require 4 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 4
          if 0 < 4 * eth.balance(this.address) / totalSupply / 3:
              revert with 0, 'not enough dividends'
          require 4 * eth.balance(this.address) / totalSupply / 3 > 0
          require 4 * eth.balance(this.address) / totalSupply / 3
          if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
              revert with 0, 'you can not buy 0 tokens'
          if not 0 / 4 * eth.balance(this.address) / totalSupply / 3:
              if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                  revert with 0, 'tokens amount not zero'
              require 0 <= dividendes
          else:
              require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 / 0 / 4 * eth.balance(this.address) / totalSupply / 3 == 4 * eth.balance(this.address) / totalSupply / 3
              require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0
              if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                  revert with 0, 'tokens amount not zero'
              require -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0
              require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= dividendes
              dividendes += -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3
          require (0 / 4 * eth.balance(this.address) / totalSupply / 3) + tokensOwner[caller] >= tokensOwner[caller]
          tokensOwner[caller] += 0 / 4 * eth.balance(this.address) / totalSupply / 3
          require (0 / 4 * eth.balance(this.address) / totalSupply / 3) + totalSupply >= totalSupply
          totalSupply += 0 / 4 * eth.balance(this.address) / totalSupply / 3
          stor3[caller] = block.number
          log Transfer(
                address from=(0 / 4 * eth.balance(this.address) / totalSupply / 3),
                address to=0,
                uint256 value=caller)
      else:
          if not stor3[caller]:
              if 10 * 10^18 * tokensOwner[caller]:
                  require not 0 / 10 * 10^18 * tokensOwner[caller]
              require totalSupply > 0
              require totalSupply
              if not dividendes:
                  if not totalSupply:
                      revert with 0, 'not enough dividends'
                  if not eth.balance(this.address):
                      revert with 0, 'not enough dividends'
                  require totalSupply > 0
                  require totalSupply
                  require eth.balance(this.address) / totalSupply
                  require 4 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 4
                  if 0 < 4 * eth.balance(this.address) / totalSupply / 3:
                      revert with 0, 'not enough dividends'
                  require 4 * eth.balance(this.address) / totalSupply / 3 > 0
                  require 4 * eth.balance(this.address) / totalSupply / 3
                  if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                      revert with 0, 'you can not buy 0 tokens'
                  if not 0 / 4 * eth.balance(this.address) / totalSupply / 3:
                      if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                          revert with 0, 'tokens amount not zero'
                      require 0 <= dividendes
                  else:
                      require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 / 0 / 4 * eth.balance(this.address) / totalSupply / 3 == 4 * eth.balance(this.address) / totalSupply / 3
                      require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0
                      if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                          revert with 0, 'tokens amount not zero'
                      require -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0
                      require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= dividendes
                      dividendes += -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3
                  require (0 / 4 * eth.balance(this.address) / totalSupply / 3) + tokensOwner[caller] >= tokensOwner[caller]
                  tokensOwner[caller] += 0 / 4 * eth.balance(this.address) / totalSupply / 3
                  require (0 / 4 * eth.balance(this.address) / totalSupply / 3) + totalSupply >= totalSupply
                  totalSupply += 0 / 4 * eth.balance(this.address) / totalSupply / 3
                  stor3[caller] = block.number
                  log Transfer(
                        address from=(0 / 4 * eth.balance(this.address) / totalSupply / 3),
                        address to=0,
                        uint256 value=caller)
              else:
                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                  if not totalSupply:
                      if 0 / totalSupply * dividendes / 100 / 10 * 10^18 < 10 * 10^6:
                          revert with 0, 'not enough dividends'
                      if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                          revert with 0, 'you can not buy 0 tokens'
                      if not 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6:
                          require 0 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                          if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                              revert with 0, 'tokens amount not zero'
                          require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                          require 0 <= dividendes
                      else:
                          require 10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 / 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 == 10 * 10^6
                          require 10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                          if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                              revert with 0, 'tokens amount not zero'
                          require (0 / totalSupply * dividendes / 100 / 10 * 10^18) - (10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                          require 10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= dividendes
                          dividendes += -10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                      require (0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + tokensOwner[caller] >= tokensOwner[caller]
                      tokensOwner[caller] += 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                      require (0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + totalSupply >= totalSupply
                      totalSupply += 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                      stor3[caller] = block.number
                      log Transfer(
                            address from=(0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6),
                            address to=0,
                            uint256 value=caller)
                  else:
                      if not eth.balance(this.address):
                          if 0 / totalSupply * dividendes / 100 / 10 * 10^18 < 10 * 10^6:
                              revert with 0, 'not enough dividends'
                          if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                              revert with 0, 'you can not buy 0 tokens'
                          if not 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6:
                              require 0 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                              if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                  revert with 0, 'tokens amount not zero'
                              require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                              require 0 <= dividendes
                          else:
                              require 10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 / 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 == 10 * 10^6
                              require 10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                              if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                  revert with 0, 'tokens amount not zero'
                              require (0 / totalSupply * dividendes / 100 / 10 * 10^18) - (10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                              require 10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= dividendes
                              dividendes += -10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                          require (0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + tokensOwner[caller] >= tokensOwner[caller]
                          tokensOwner[caller] += 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                          require (0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + totalSupply >= totalSupply
                          totalSupply += 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                          stor3[caller] = block.number
                          log Transfer(
                                address from=(0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6),
                                address to=0,
                                uint256 value=caller)
                      else:
                          require totalSupply > 0
                          require totalSupply
                          if not eth.balance(this.address) / totalSupply:
                              require 0 / totalSupply * dividendes / 100 / 10 * 10^18 < 0
                              revert with 0, 'not enough dividends'
                          require 4 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 4
                          if 0 / totalSupply * dividendes / 100 / 10 * 10^18 < 4 * eth.balance(this.address) / totalSupply / 3:
                              revert with 0, 'not enough dividends'
                          require 4 * eth.balance(this.address) / totalSupply / 3 > 0
                          require 4 * eth.balance(this.address) / totalSupply / 3
                          if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                              revert with 0, 'you can not buy 0 tokens'
                          if not 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3:
                              require 0 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                              if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                  revert with 0, 'tokens amount not zero'
                              require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                              require 0 <= dividendes
                          else:
                              require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 / 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 == 4 * eth.balance(this.address) / totalSupply / 3
                              require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                              if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                  revert with 0, 'tokens amount not zero'
                              require (0 / totalSupply * dividendes / 100 / 10 * 10^18) - (4 * eth.balance(this.address) / totalSupply / 3 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3) <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                              require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= dividendes
                              dividendes += -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3
                          require (0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3) + tokensOwner[caller] >= tokensOwner[caller]
                          tokensOwner[caller] += 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3
                          require (0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3) + totalSupply >= totalSupply
                          totalSupply += 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3
                          stor3[caller] = block.number
                          log Transfer(
                                address from=(0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3),
                                address to=0,
                                uint256 value=caller)
          else:
              require stor3[caller] <= block.number
              if block.number - stor3[caller] / 6000 <= 100:
                  if not 10 * 10^18 * tokensOwner[caller]:
                      require totalSupply > 0
                      require totalSupply
                      if not dividendes:
                          if not totalSupply:
                              revert with 0, 'not enough dividends'
                          if not eth.balance(this.address):
                              revert with 0, 'not enough dividends'
                          require totalSupply > 0
                          require totalSupply
                          require eth.balance(this.address) / totalSupply
                          require 4 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 4
                          if 0 < 4 * eth.balance(this.address) / totalSupply / 3:
                              revert with 0, 'not enough dividends'
                          require 4 * eth.balance(this.address) / totalSupply / 3 > 0
                          require 4 * eth.balance(this.address) / totalSupply / 3
                          if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                              revert with 0, 'you can not buy 0 tokens'
                          if not 0 / 4 * eth.balance(this.address) / totalSupply / 3:
                              if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                  revert with 0, 'tokens amount not zero'
                              require 0 <= dividendes
                          else:
                              require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 / 0 / 4 * eth.balance(this.address) / totalSupply / 3 == 4 * eth.balance(this.address) / totalSupply / 3
                              require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0
                              if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                  revert with 0, 'tokens amount not zero'
                              require -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0
                              require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= dividendes
                              dividendes += -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3
                          require (0 / 4 * eth.balance(this.address) / totalSupply / 3) + tokensOwner[caller] >= tokensOwner[caller]
                          tokensOwner[caller] += 0 / 4 * eth.balance(this.address) / totalSupply / 3
                          require (0 / 4 * eth.balance(this.address) / totalSupply / 3) + totalSupply >= totalSupply
                          totalSupply += 0 / 4 * eth.balance(this.address) / totalSupply / 3
                          stor3[caller] = block.number
                          log Transfer(
                                address from=(0 / 4 * eth.balance(this.address) / totalSupply / 3),
                                address to=0,
                                uint256 value=caller)
                      else:
                          require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                          if not totalSupply:
                              if 0 / totalSupply * dividendes / 100 / 10 * 10^18 < 10 * 10^6:
                                  revert with 0, 'not enough dividends'
                              if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                  revert with 0, 'you can not buy 0 tokens'
                              if not 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6:
                                  require 0 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                  if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                      revert with 0, 'tokens amount not zero'
                                  require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                  require 0 <= dividendes
                              else:
                                  require 10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 / 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 == 10 * 10^6
                                  require 10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                  if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                      revert with 0, 'tokens amount not zero'
                                  require (0 / totalSupply * dividendes / 100 / 10 * 10^18) - (10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                  require 10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= dividendes
                                  dividendes += -10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                              require (0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + tokensOwner[caller] >= tokensOwner[caller]
                              tokensOwner[caller] += 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                              require (0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + totalSupply >= totalSupply
                              totalSupply += 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                              stor3[caller] = block.number
                              log Transfer(
                                    address from=(0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6),
                                    address to=0,
                                    uint256 value=caller)
                          else:
                              if not eth.balance(this.address):
                                  if 0 / totalSupply * dividendes / 100 / 10 * 10^18 < 10 * 10^6:
                                      revert with 0, 'not enough dividends'
                                  if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                      revert with 0, 'you can not buy 0 tokens'
                                  if not 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6:
                                      require 0 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                      if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                          revert with 0, 'tokens amount not zero'
                                      require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                      require 0 <= dividendes
                                  else:
                                      require 10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 / 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 == 10 * 10^6
                                      require 10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                      if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                          revert with 0, 'tokens amount not zero'
                                      require (0 / totalSupply * dividendes / 100 / 10 * 10^18) - (10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                      require 10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= dividendes
                                      dividendes += -10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                                  require (0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + tokensOwner[caller] >= tokensOwner[caller]
                                  tokensOwner[caller] += 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                                  require (0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + totalSupply >= totalSupply
                                  totalSupply += 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                                  stor3[caller] = block.number
                                  log Transfer(
                                        address from=(0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6),
                                        address to=0,
                                        uint256 value=caller)
                              else:
                                  require totalSupply > 0
                                  require totalSupply
                                  if not eth.balance(this.address) / totalSupply:
                                      require 0 / totalSupply * dividendes / 100 / 10 * 10^18 < 0
                                      revert with 0, 'not enough dividends'
                                  require 4 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 4
                                  if 0 / totalSupply * dividendes / 100 / 10 * 10^18 < 4 * eth.balance(this.address) / totalSupply / 3:
                                      revert with 0, 'not enough dividends'
                                  require 4 * eth.balance(this.address) / totalSupply / 3 > 0
                                  require 4 * eth.balance(this.address) / totalSupply / 3
                                  if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                      revert with 0, 'you can not buy 0 tokens'
                                  if not 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3:
                                      require 0 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                      if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                          revert with 0, 'tokens amount not zero'
                                      require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                      require 0 <= dividendes
                                  else:
                                      require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 / 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 == 4 * eth.balance(this.address) / totalSupply / 3
                                      require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                      if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                          revert with 0, 'tokens amount not zero'
                                      require (0 / totalSupply * dividendes / 100 / 10 * 10^18) - (4 * eth.balance(this.address) / totalSupply / 3 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3) <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                      require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= dividendes
                                      dividendes += -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3
                                  require (0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3) + tokensOwner[caller] >= tokensOwner[caller]
                                  tokensOwner[caller] += 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3
                                  require (0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3) + totalSupply >= totalSupply
                                  totalSupply += 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3
                                  stor3[caller] = block.number
                                  log Transfer(
                                        address from=(0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3),
                                        address to=0,
                                        uint256 value=caller)
                  else:
                      require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == block.number - stor3[caller] / 6000
                      require totalSupply > 0
                      require totalSupply
                      if not dividendes:
                          if not totalSupply:
                              revert with 0, 'not enough dividends'
                          if not eth.balance(this.address):
                              revert with 0, 'not enough dividends'
                          require totalSupply > 0
                          require totalSupply
                          require eth.balance(this.address) / totalSupply
                          require 4 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 4
                          if 0 < 4 * eth.balance(this.address) / totalSupply / 3:
                              revert with 0, 'not enough dividends'
                          require 4 * eth.balance(this.address) / totalSupply / 3 > 0
                          require 4 * eth.balance(this.address) / totalSupply / 3
                          if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                              revert with 0, 'you can not buy 0 tokens'
                          if not 0 / 4 * eth.balance(this.address) / totalSupply / 3:
                              if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                  revert with 0, 'tokens amount not zero'
                              require 0 <= dividendes
                          else:
                              require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 / 0 / 4 * eth.balance(this.address) / totalSupply / 3 == 4 * eth.balance(this.address) / totalSupply / 3
                              require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0
                              if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                  revert with 0, 'tokens amount not zero'
                              require -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0
                              require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= dividendes
                              dividendes += -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3
                          require (0 / 4 * eth.balance(this.address) / totalSupply / 3) + tokensOwner[caller] >= tokensOwner[caller]
                          tokensOwner[caller] += 0 / 4 * eth.balance(this.address) / totalSupply / 3
                          require (0 / 4 * eth.balance(this.address) / totalSupply / 3) + totalSupply >= totalSupply
                          totalSupply += 0 / 4 * eth.balance(this.address) / totalSupply / 3
                          stor3[caller] = block.number
                          log Transfer(
                                address from=(0 / 4 * eth.balance(this.address) / totalSupply / 3),
                                address to=0,
                                uint256 value=caller)
                      else:
                          require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply
                          if not totalSupply:
                              if 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 < 10 * 10^6:
                                  revert with 0, 'not enough dividends'
                              if 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                  revert with 0, 'you can not buy 0 tokens'
                              if not 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6:
                                  require 0 <= 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                  if 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                      revert with 0, 'tokens amount not zero'
                                  require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 <= 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                  require 0 <= dividendes
                              else:
                                  require 10 * 10^6 * 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 / 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 == 10 * 10^6
                                  require 10 * 10^6 * 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                  if 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                      revert with 0, 'tokens amount not zero'
                                  require (10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18) - (10 * 10^6 * 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) <= 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                  require 10 * 10^6 * 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= dividendes
                                  dividendes += -10 * 10^6 * 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                              require (10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + tokensOwner[caller] >= tokensOwner[caller]
                              tokensOwner[caller] += 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                              require (10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + totalSupply >= totalSupply
                              totalSupply += 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                              stor3[caller] = block.number
                              log Transfer(
                                    address from=(10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6),
                                    address to=0,
                                    uint256 value=caller)
                          else:
                              if not eth.balance(this.address):
                                  if 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 < 10 * 10^6:
                                      revert with 0, 'not enough dividends'
                                  if 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                      revert with 0, 'you can not buy 0 tokens'
                                  if not 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6:
                                      require 0 <= 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                      if 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                          revert with 0, 'tokens amount not zero'
                                      require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 <= 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                      require 0 <= dividendes
                                  else:
                                      require 10 * 10^6 * 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 / 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 == 10 * 10^6
                                      require 10 * 10^6 * 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                      if 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                          revert with 0, 'tokens amount not zero'
                                      require (10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18) - (10 * 10^6 * 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) <= 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                      require 10 * 10^6 * 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= dividendes
                                      dividendes += -10 * 10^6 * 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                                  require (10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + tokensOwner[caller] >= tokensOwner[caller]
                                  tokensOwner[caller] += 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                                  require (10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + totalSupply >= totalSupply
                                  totalSupply += 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                                  stor3[caller] = block.number
                                  log Transfer(
                                        address from=(10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6),
                                        address to=0,
                                        uint256 value=caller)
                              else:
                                  require totalSupply > 0
                                  require totalSupply
                                  if not eth.balance(this.address) / totalSupply:
                                      require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 < 0
                                      revert with 0, 'not enough dividends'
                                  require 4 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 4
                                  if 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 < 4 * eth.balance(this.address) / totalSupply / 3:
                                      revert with 0, 'not enough dividends'
                                  require 4 * eth.balance(this.address) / totalSupply / 3 > 0
                                  require 4 * eth.balance(this.address) / totalSupply / 3
                                  if 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                      revert with 0, 'you can not buy 0 tokens'
                                  if not 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3:
                                      require 0 <= 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                      if 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                          revert with 0, 'tokens amount not zero'
                                      require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 <= 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                      require 0 <= dividendes
                                  else:
                                      require 4 * eth.balance(this.address) / totalSupply / 3 * 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 / 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 == 4 * eth.balance(this.address) / totalSupply / 3
                                      require 4 * eth.balance(this.address) / totalSupply / 3 * 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                      if 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                          revert with 0, 'tokens amount not zero'
                                      require (10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18) - (4 * eth.balance(this.address) / totalSupply / 3 * 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3) <= 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                      require 4 * eth.balance(this.address) / totalSupply / 3 * 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= dividendes
                                      dividendes += -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3
                                  require (10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3) + tokensOwner[caller] >= tokensOwner[caller]
                                  tokensOwner[caller] += 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3
                                  require (10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3) + totalSupply >= totalSupply
                                  totalSupply += 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3
                                  stor3[caller] = block.number
                                  log Transfer(
                                        address from=(10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3),
                                        address to=0,
                                        uint256 value=caller)
              else:
                  if not 10 * 10^18 * tokensOwner[caller]:
                      require totalSupply > 0
                      require totalSupply
                      if not dividendes:
                          if not totalSupply:
                              revert with 0, 'not enough dividends'
                          if not eth.balance(this.address):
                              revert with 0, 'not enough dividends'
                          require totalSupply > 0
                          require totalSupply
                          require eth.balance(this.address) / totalSupply
                          require 4 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 4
                          if 0 < 4 * eth.balance(this.address) / totalSupply / 3:
                              revert with 0, 'not enough dividends'
                          require 4 * eth.balance(this.address) / totalSupply / 3 > 0
                          require 4 * eth.balance(this.address) / totalSupply / 3
                          if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                              revert with 0, 'you can not buy 0 tokens'
                          if not 0 / 4 * eth.balance(this.address) / totalSupply / 3:
                              if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                  revert with 0, 'tokens amount not zero'
                              require 0 <= dividendes
                          else:
                              require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 / 0 / 4 * eth.balance(this.address) / totalSupply / 3 == 4 * eth.balance(this.address) / totalSupply / 3
                              require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0
                              if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                  revert with 0, 'tokens amount not zero'
                              require -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0
                              require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= dividendes
                              dividendes += -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3
                          require (0 / 4 * eth.balance(this.address) / totalSupply / 3) + tokensOwner[caller] >= tokensOwner[caller]
                          tokensOwner[caller] += 0 / 4 * eth.balance(this.address) / totalSupply / 3
                          require (0 / 4 * eth.balance(this.address) / totalSupply / 3) + totalSupply >= totalSupply
                          totalSupply += 0 / 4 * eth.balance(this.address) / totalSupply / 3
                          stor3[caller] = block.number
                          log Transfer(
                                address from=(0 / 4 * eth.balance(this.address) / totalSupply / 3),
                                address to=0,
                                uint256 value=caller)
                      else:
                          require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                          if not totalSupply:
                              if 0 / totalSupply * dividendes / 100 / 10 * 10^18 < 10 * 10^6:
                                  revert with 0, 'not enough dividends'
                              if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                  revert with 0, 'you can not buy 0 tokens'
                              if not 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6:
                                  require 0 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                  if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                      revert with 0, 'tokens amount not zero'
                                  require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                  require 0 <= dividendes
                              else:
                                  require 10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 / 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 == 10 * 10^6
                                  require 10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                  if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                      revert with 0, 'tokens amount not zero'
                                  require (0 / totalSupply * dividendes / 100 / 10 * 10^18) - (10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                  require 10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= dividendes
                                  dividendes += -10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                              require (0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + tokensOwner[caller] >= tokensOwner[caller]
                              tokensOwner[caller] += 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                              require (0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + totalSupply >= totalSupply
                              totalSupply += 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                              stor3[caller] = block.number
                              log Transfer(
                                    address from=(0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6),
                                    address to=0,
                                    uint256 value=caller)
                          else:
                              if not eth.balance(this.address):
                                  if 0 / totalSupply * dividendes / 100 / 10 * 10^18 < 10 * 10^6:
                                      revert with 0, 'not enough dividends'
                                  if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                      revert with 0, 'you can not buy 0 tokens'
                                  if not 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6:
                                      require 0 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                      if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                          revert with 0, 'tokens amount not zero'
                                      require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                      require 0 <= dividendes
                                  else:
                                      require 10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 / 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 == 10 * 10^6
                                      require 10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                      if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                          revert with 0, 'tokens amount not zero'
                                      require (0 / totalSupply * dividendes / 100 / 10 * 10^18) - (10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                      require 10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= dividendes
                                      dividendes += -10 * 10^6 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                                  require (0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + tokensOwner[caller] >= tokensOwner[caller]
                                  tokensOwner[caller] += 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                                  require (0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + totalSupply >= totalSupply
                                  totalSupply += 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                                  stor3[caller] = block.number
                                  log Transfer(
                                        address from=(0 / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6),
                                        address to=0,
                                        uint256 value=caller)
                              else:
                                  require totalSupply > 0
                                  require totalSupply
                                  if not eth.balance(this.address) / totalSupply:
                                      require 0 / totalSupply * dividendes / 100 / 10 * 10^18 < 0
                                      revert with 0, 'not enough dividends'
                                  require 4 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 4
                                  if 0 / totalSupply * dividendes / 100 / 10 * 10^18 < 4 * eth.balance(this.address) / totalSupply / 3:
                                      revert with 0, 'not enough dividends'
                                  require 4 * eth.balance(this.address) / totalSupply / 3 > 0
                                  require 4 * eth.balance(this.address) / totalSupply / 3
                                  if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                      revert with 0, 'you can not buy 0 tokens'
                                  if not 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3:
                                      require 0 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                      if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                          revert with 0, 'tokens amount not zero'
                                      require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                      require 0 <= dividendes
                                  else:
                                      require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 / 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 == 4 * eth.balance(this.address) / totalSupply / 3
                                      require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                      if 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                          revert with 0, 'tokens amount not zero'
                                      require (0 / totalSupply * dividendes / 100 / 10 * 10^18) - (4 * eth.balance(this.address) / totalSupply / 3 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3) <= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                                      require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= dividendes
                                      dividendes += -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3
                                  require (0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3) + tokensOwner[caller] >= tokensOwner[caller]
                                  tokensOwner[caller] += 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3
                                  require (0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3) + totalSupply >= totalSupply
                                  totalSupply += 0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3
                                  stor3[caller] = block.number
                                  log Transfer(
                                        address from=(0 / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3),
                                        address to=0,
                                        uint256 value=caller)
                  else:
                      require 1000 * 10^18 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == 100
                      require totalSupply > 0
                      require totalSupply
                      if not dividendes:
                          if not totalSupply:
                              revert with 0, 'not enough dividends'
                          if not eth.balance(this.address):
                              revert with 0, 'not enough dividends'
                          require totalSupply > 0
                          require totalSupply
                          require eth.balance(this.address) / totalSupply
                          require 4 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 4
                          if 0 < 4 * eth.balance(this.address) / totalSupply / 3:
                              revert with 0, 'not enough dividends'
                          require 4 * eth.balance(this.address) / totalSupply / 3 > 0
                          require 4 * eth.balance(this.address) / totalSupply / 3
                          if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                              revert with 0, 'you can not buy 0 tokens'
                          if not 0 / 4 * eth.balance(this.address) / totalSupply / 3:
                              if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                  revert with 0, 'tokens amount not zero'
                              require 0 <= dividendes
                          else:
                              require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 / 0 / 4 * eth.balance(this.address) / totalSupply / 3 == 4 * eth.balance(this.address) / totalSupply / 3
                              require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0
                              if 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                  revert with 0, 'tokens amount not zero'
                              require -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0
                              require 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3 <= dividendes
                              dividendes += -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 0 / 4 * eth.balance(this.address) / totalSupply / 3
                          require (0 / 4 * eth.balance(this.address) / totalSupply / 3) + tokensOwner[caller] >= tokensOwner[caller]
                          tokensOwner[caller] += 0 / 4 * eth.balance(this.address) / totalSupply / 3
                          require (0 / 4 * eth.balance(this.address) / totalSupply / 3) + totalSupply >= totalSupply
                          totalSupply += 0 / 4 * eth.balance(this.address) / totalSupply / 3
                          stor3[caller] = block.number
                          log Transfer(
                                address from=(0 / 4 * eth.balance(this.address) / totalSupply / 3),
                                address to=0,
                                uint256 value=caller)
                      else:
                          require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 1000 * 10^18 * tokensOwner[caller] / totalSupply
                          if not totalSupply:
                              if 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 < 10 * 10^6:
                                  revert with 0, 'not enough dividends'
                              if 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                  revert with 0, 'you can not buy 0 tokens'
                              if not 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6:
                                  require 0 <= 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                  if 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                      revert with 0, 'tokens amount not zero'
                                  require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 <= 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                  require 0 <= dividendes
                              else:
                                  require 10 * 10^6 * 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 / 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 == 10 * 10^6
                                  require 10 * 10^6 * 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                  if 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                      revert with 0, 'tokens amount not zero'
                                  require (1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18) - (10 * 10^6 * 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) <= 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                  require 10 * 10^6 * 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= dividendes
                                  dividendes += -10 * 10^6 * 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                              require (1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + tokensOwner[caller] >= tokensOwner[caller]
                              tokensOwner[caller] += 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                              require (1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + totalSupply >= totalSupply
                              totalSupply += 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                              stor3[caller] = block.number
                              log Transfer(
                                    address from=(1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6),
                                    address to=0,
                                    uint256 value=caller)
                          else:
                              if not eth.balance(this.address):
                                  if 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 < 10 * 10^6:
                                      revert with 0, 'not enough dividends'
                                  if 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                      revert with 0, 'you can not buy 0 tokens'
                                  if not 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6:
                                      require 0 <= 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                      if 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                          revert with 0, 'tokens amount not zero'
                                      require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 <= 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                      require 0 <= dividendes
                                  else:
                                      require 10 * 10^6 * 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 / 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 == 10 * 10^6
                                      require 10 * 10^6 * 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                      if 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= 0:
                                          revert with 0, 'tokens amount not zero'
                                      require (1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18) - (10 * 10^6 * 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) <= 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                      require 10 * 10^6 * 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6 <= dividendes
                                      dividendes += -10 * 10^6 * 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                                  require (1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + tokensOwner[caller] >= tokensOwner[caller]
                                  tokensOwner[caller] += 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                                  require (1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6) + totalSupply >= totalSupply
                                  totalSupply += 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6
                                  stor3[caller] = block.number
                                  log Transfer(
                                        address from=(1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 10 * 10^6),
                                        address to=0,
                                        uint256 value=caller)
                              else:
                                  require totalSupply > 0
                                  require totalSupply
                                  if not eth.balance(this.address) / totalSupply:
                                      require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 < 0
                                      revert with 0, 'not enough dividends'
                                  require 4 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 4
                                  if 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 < 4 * eth.balance(this.address) / totalSupply / 3:
                                      revert with 0, 'not enough dividends'
                                  require 4 * eth.balance(this.address) / totalSupply / 3 > 0
                                  require 4 * eth.balance(this.address) / totalSupply / 3
                                  if 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                      revert with 0, 'you can not buy 0 tokens'
                                  if not 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3:
                                      require 0 <= 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                      if 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                          revert with 0, 'tokens amount not zero'
                                      require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 <= 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                      require 0 <= dividendes
                                  else:
                                      require 4 * eth.balance(this.address) / totalSupply / 3 * 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 / 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 == 4 * eth.balance(this.address) / totalSupply / 3
                                      require 4 * eth.balance(this.address) / totalSupply / 3 * 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                      if 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= 0:
                                          revert with 0, 'tokens amount not zero'
                                      require (1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18) - (4 * eth.balance(this.address) / totalSupply / 3 * 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3) <= 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18
                                      require 4 * eth.balance(this.address) / totalSupply / 3 * 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3 <= dividendes
                                      dividendes += -1 * 4 * eth.balance(this.address) / totalSupply / 3 * 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3
                                  require (1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3) + tokensOwner[caller] >= tokensOwner[caller]
                                  tokensOwner[caller] += 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3
                                  require (1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3) + totalSupply >= totalSupply
                                  totalSupply += 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3
                                  stor3[caller] = block.number
                                  log Transfer(
                                        address from=(1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 / 4 * eth.balance(this.address) / totalSupply / 3),
                                        address to=0,
                                        uint256 value=caller)
  return 1

def withdraw(uint256 amount) payable: 
  require calldata.size - 4 >= 32
  if ext_code.size(caller):
      revert with 0, 32, 32, 0xfe74686520636f6e74726163742063616e206e6f7420686f6c6420746f6b656e
  if amount <= 0:
      revert with 0, 'cannot pass 0 value'
  if tokensOwner[caller] < amount:
      revert with 0, 'you do not have so many tokens'
  if not totalSupply:
      if amount <= 0:
          revert with 0, '0 tokens cannot be counted'
      require 10 * 10^6 * amount / 10 * 10^6 == amount
      if not 10 * 10^6 * amount:
          if not tokensOwner[caller]:
              require 0 <= 10 * 10^6 * amount
              require amount <= totalSupply
              totalSupply -= amount
              if tokensOwner[caller] == amount:
                  stor3[caller] = 0
                  tokensOwner[caller] = 0
              else:
                  stor3[caller] = block.number
                  require amount <= tokensOwner[caller]
                  tokensOwner[caller] -= amount
              if 10 * 10^6 * amount <= eth.balance(this.address):
                  call caller with:
                     value 10 * 10^6 * amount wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  log WithdrawTokens(
                        address destination=(10 * 10^6 * amount),
                        uint256 amount=caller)
              else:
                  call caller with:
                     value eth.balance(this.address) wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  log WithdrawTokens(
                        address destination=eth.balance(this.address),
                        uint256 amount=caller)
              log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                 0,
              log 0x0: 0
              return 1
          require 10 * 10^18 * tokensOwner[caller] / tokensOwner[caller] == 10 * 10^18
          if not 10 * 10^18 * tokensOwner[caller]:
              if dividendes:
                  require not 0 / dividendes
              require 0 <= 10 * 10^6 * amount
              require amount <= totalSupply
              totalSupply -= amount
              if tokensOwner[caller] == amount:
                  stor3[caller] = 0
                  tokensOwner[caller] = 0
              else:
                  stor3[caller] = block.number
                  require amount <= tokensOwner[caller]
                  tokensOwner[caller] -= amount
              if 10 * 10^6 * amount <= eth.balance(this.address):
                  call caller with:
                     value 10 * 10^6 * amount wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  log WithdrawTokens(
                        address destination=(10 * 10^6 * amount),
                        uint256 amount=caller)
              else:
                  call caller with:
                     value eth.balance(this.address) wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  log WithdrawTokens(
                        address destination=eth.balance(this.address),
                        uint256 amount=caller)
              log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                 0,
              log 0x0: 0
              return 1
          if stor3[caller]:
              require stor3[caller] <= block.number
              if block.number - stor3[caller] / 6000 > 100:
                  if 10 * 10^18 * tokensOwner[caller]:
                      require 1000 * 10^18 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == 100
                      require totalSupply > 0
                      require totalSupply
                      if dividendes:
                          require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 1000 * 10^18 * tokensOwner[caller] / totalSupply
                      require 0 <= 10 * 10^6 * amount
                      require amount <= totalSupply
                      totalSupply -= amount
                  else:
                      require totalSupply > 0
                      require totalSupply
                      if dividendes:
                          require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                          require 0 <= 10 * 10^6 * amount
                          require amount <= totalSupply
                          totalSupply -= amount
                          if 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= 0:
                      else:
                          require 0 <= 10 * 10^6 * amount
                          require amount <= totalSupply
                          totalSupply -= amount
                          if tokensOwner[caller] != amount:
                              stor3[caller] = block.number
                          else:
                              stor3[caller] = 0
                              tokensOwner[caller] = 0
              else:
                  if 10 * 10^18 * tokensOwner[caller]:
                      require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == block.number - stor3[caller] / 6000
                      require totalSupply > 0
                      require totalSupply
                      if dividendes:
                          require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply
                          require 0 <= 10 * 10^6 * amount
                          require amount <= totalSupply
                          totalSupply -= amount
                          if 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / 100 / 10 * 10^18 <= 0:
                      else:
                          require 0 <= 10 * 10^6 * amount
                          require amount <= totalSupply
                          totalSupply -= amount
                          if tokensOwner[caller] != amount:
                              stor3[caller] = block.number
                          else:
                              stor3[caller] = 0
                              tokensOwner[caller] = 0
                  else:
                      require totalSupply > 0
                      require totalSupply
                      if not dividendes:
                          require 0 <= 10 * 10^6 * amount
                          require amount <= totalSupply
                          totalSupply -= amount
                          if tokensOwner[caller] != amount:
                              stor3[caller] = block.number
                          else:
                              stor3[caller] = 0
                              tokensOwner[caller] = 0
                      else:
                          require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                          require 0 <= 10 * 10^6 * amount
                          require amount <= totalSupply
                          totalSupply -= amount
                          if 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= 0:
                              if tokensOwner[caller] != amount:
                                  stor3[caller] = block.number
                              else:
                                  stor3[caller] = 0
                                  tokensOwner[caller] = 0
          else:
              if 10 * 10^18 * tokensOwner[caller]:
                  require not 0 / 10 * 10^18 * tokensOwner[caller]
                  require totalSupply > 0
                  require totalSupply
                  if not dividendes:
                      require 0 <= 10 * 10^6 * amount
                      require amount <= totalSupply
                      totalSupply -= amount
                      if tokensOwner[caller] == amount:
                          stor3[caller] = 0
                          tokensOwner[caller] = 0
                          if 10 * 10^6 * amount <= eth.balance(this.address):
                              call caller with:
                                 value 10 * 10^6 * amount wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log WithdrawTokens(
                                    address destination=(10 * 10^6 * amount),
                                    uint256 amount=caller)
                          else:
                              call caller with:
                                 value eth.balance(this.address) wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log WithdrawTokens(
                                    address destination=eth.balance(this.address),
                                    uint256 amount=caller)
                          log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                             0,
                          log 0x0: 0
                          return 1
                      stor3[caller] = block.number
                      require amount <= tokensOwner[caller]
                      tokensOwner[caller] -= amount
                      if 10 * 10^6 * amount > eth.balance(this.address):
                          call caller with:
                             value eth.balance(this.address) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          call caller with:
                             value 10 * 10^6 * amount wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log WithdrawTokens(
                                address destination=(10 * 10^6 * amount),
                                uint256 amount=caller)
                          log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                             0,
                          log 0x0: 0
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                  require 0 <= 10 * 10^6 * amount
                  require amount <= totalSupply
                  totalSupply -= amount
                  if 0 / totalSupply * dividendes / 100 / 10 * 10^18 > 0:
                      require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= dividendes
                      dividendes -= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                      require (0 / totalSupply * dividendes / 100 / 10 * 10^18) + (10 * 10^6 * amount) >= 10 * 10^6 * amount
                      log WithdrawDividendes(
                            address customerAddress=(0 / totalSupply * dividendes / 100 / 10 * 10^18),
                            uint256 dividendesAmount=caller)
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  if tokensOwner[caller] != amount:
                      stor3[caller] = block.number
                      require amount <= tokensOwner[caller]
                      tokensOwner[caller] -= amount
                      if 10 * 10^6 * amount <= eth.balance(this.address):
                          call caller with:
                             value 10 * 10^6 * amount wei
                               gas 2300 * is_zero(value) wei
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  stor3[caller] = 0
                  tokensOwner[caller] = 0
                  if 10 * 10^6 * amount <= eth.balance(this.address):
                      call caller with:
                         value 10 * 10^6 * amount wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log WithdrawTokens(
                            address destination=(10 * 10^6 * amount),
                            uint256 amount=caller)
                  else:
                      call caller with:
                         value eth.balance(this.address) wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log WithdrawTokens(
                            address destination=eth.balance(this.address),
                            uint256 amount=caller)
                  log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                     0,
                  log 0x0: 0
                  return 1
              require totalSupply > 0
              require totalSupply
              if not dividendes:
                  require 0 <= 10 * 10^6 * amount
                  require amount <= totalSupply
                  totalSupply -= amount
                  if tokensOwner[caller] == amount:
                      stor3[caller] = 0
                      tokensOwner[caller] = 0
                      if 10 * 10^6 * amount <= eth.balance(this.address):
                          call caller with:
                             value 10 * 10^6 * amount wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log WithdrawTokens(
                                address destination=(10 * 10^6 * amount),
                                uint256 amount=caller)
                      else:
                          call caller with:
                             value eth.balance(this.address) wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log WithdrawTokens(
                                address destination=eth.balance(this.address),
                                uint256 amount=caller)
                      log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                         0,
                      log 0x0: 0
                      return 1
                  stor3[caller] = block.number
                  require amount <= tokensOwner[caller]
                  tokensOwner[caller] -= amount
                  if 10 * 10^6 * amount <= eth.balance(this.address):
                      call caller with:
                         value 10 * 10^6 * amount wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log WithdrawTokens(
                            address destination=(10 * 10^6 * amount),
                            uint256 amount=caller)
                      log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                         0,
                      log 0x0: 0
                      return 1
                  call caller with:
                     value eth.balance(this.address) wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  log WithdrawTokens(
                        address destination=eth.balance(this.address),
                        uint256 amount=caller)
                  log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                     0,
                  log 0x0: 0
              else:
                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                  require 0 <= 10 * 10^6 * amount
                  require amount <= totalSupply
                  totalSupply -= amount
                  if 0 / totalSupply * dividendes / 100 / 10 * 10^18 > 0:
                      require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= dividendes
                      dividendes -= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                      require (0 / totalSupply * dividendes / 100 / 10 * 10^18) + (10 * 10^6 * amount) >= 10 * 10^6 * amount
                      log WithdrawDividendes(
                            address customerAddress=(0 / totalSupply * dividendes / 100 / 10 * 10^18),
                            uint256 dividendesAmount=caller)
                  else:
                      if tokensOwner[caller] == amount:
                          stor3[caller] = 0
                          tokensOwner[caller] = 0
                          if 10 * 10^6 * amount <= eth.balance(this.address):
                              call caller with:
                                 value 10 * 10^6 * amount wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log WithdrawTokens(
                                    address destination=(10 * 10^6 * amount),
                                    uint256 amount=caller)
                          else:
                              call caller with:
                                 value eth.balance(this.address) wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log WithdrawTokens(
                                    address destination=eth.balance(this.address),
                                    uint256 amount=caller)
                          log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                             0,
                          log 0x0: 0
                          return 1
                      stor3[caller] = block.number
                      require amount <= tokensOwner[caller]
                      tokensOwner[caller] -= amount
                      if 10 * 10^6 * amount > eth.balance(this.address):
                          call caller with:
                             value eth.balance(this.address) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          call caller with:
                             value 10 * 10^6 * amount wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log WithdrawTokens(
                                address destination=(10 * 10^6 * amount),
                                uint256 amount=caller)
                          log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                             0,
                          log 0x0: 0
          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
      require 30 * 10^6 * amount / 10 * 10^6 * amount == 3
      if not tokensOwner[caller]:
          require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
          require amount <= totalSupply
          totalSupply -= amount
          if tokensOwner[caller] == amount:
              stor3[caller] = 0
              tokensOwner[caller] = 0
          else:
              stor3[caller] = block.number
              require amount <= tokensOwner[caller]
              tokensOwner[caller] -= amount
      else:
          require 10 * 10^18 * tokensOwner[caller] / tokensOwner[caller] == 10 * 10^18
          if not 10 * 10^18 * tokensOwner[caller]:
              if dividendes:
                  require not 0 / dividendes
              require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
              require amount <= totalSupply
              totalSupply -= amount
              if tokensOwner[caller] == amount:
                  stor3[caller] = 0
                  tokensOwner[caller] = 0
              else:
                  stor3[caller] = block.number
                  require amount <= tokensOwner[caller]
                  tokensOwner[caller] -= amount
          else:
              if stor3[caller]:
                  require stor3[caller] <= block.number
                  if block.number - stor3[caller] / 6000 > 100:
                      if 10 * 10^18 * tokensOwner[caller]:
                          require 1000 * 10^18 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == 100
                          require totalSupply > 0
                          require totalSupply
                          if dividendes:
                              require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 1000 * 10^18 * tokensOwner[caller] / totalSupply
                              require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
                              require amount <= totalSupply
                          else:
                              require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
                              require amount <= totalSupply
                              totalSupply -= amount
                      else:
                          require totalSupply > 0
                          require totalSupply
                          if dividendes:
                              require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                          require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
                          require amount <= totalSupply
                          totalSupply -= amount
                  else:
                      if 10 * 10^18 * tokensOwner[caller]:
                          require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == block.number - stor3[caller] / 6000
                          require totalSupply > 0
                          require totalSupply
                          if dividendes:
                              require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply
                          require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
                          require amount <= totalSupply
                          totalSupply -= amount
                      else:
                          require totalSupply > 0
                          require totalSupply
                          if dividendes:
                              require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                              require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
                              require amount <= totalSupply
                              totalSupply -= amount
                              if 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= 0:
                          else:
                              require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
                              require amount <= totalSupply
                              totalSupply -= amount
                              if tokensOwner[caller] != amount:
                                  stor3[caller] = block.number
                              else:
                                  stor3[caller] = 0
                                  tokensOwner[caller] = 0
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              if not 10 * 10^18 * tokensOwner[caller]:
                  require totalSupply > 0
                  require totalSupply
                  if not dividendes:
                      require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
                      require amount <= totalSupply
                      totalSupply -= amount
                      if tokensOwner[caller] == amount:
                          stor3[caller] = 0
                          tokensOwner[caller] = 0
                          if (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) <= eth.balance(this.address):
                              call caller with:
                                 value (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log WithdrawTokens(
                                    address destination=((10 * 10^6 * amount) - (30 * 10^6 * amount / 100)),
                                    uint256 amount=caller)
                          else:
                              call caller with:
                                 value eth.balance(this.address) wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log WithdrawTokens(
                                    address destination=eth.balance(this.address),
                                    uint256 amount=caller)
                          log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                             (30 * 10^6 * amount / 100),
                          log 0x0: (30 * 10^6 * amount / 100)
                          return 1
                      stor3[caller] = block.number
                      require amount <= tokensOwner[caller]
                      tokensOwner[caller] -= amount
                      if (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) > eth.balance(this.address):
                          call caller with:
                             value eth.balance(this.address) wei
                               gas 2300 * is_zero(value) wei
                      else:
                          call caller with:
                             value (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log WithdrawTokens(
                                address destination=((10 * 10^6 * amount) - (30 * 10^6 * amount / 100)),
                                uint256 amount=caller)
                          log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                             (30 * 10^6 * amount / 100),
                          log 0x0: (30 * 10^6 * amount / 100)
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                  require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
                  require amount <= totalSupply
                  totalSupply -= amount
                  if 0 / totalSupply * dividendes / 100 / 10 * 10^18 > 0:
                      require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= dividendes
                      dividendes -= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                      require 0 / totalSupply * dividendes / 100 / 10 * 10^18 >= 0
                      log WithdrawDividendes(
                            address customerAddress=(0 / totalSupply * dividendes / 100 / 10 * 10^18),
                            uint256 dividendesAmount=caller)
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  if tokensOwner[caller] != amount:
                      stor3[caller] = block.number
                      require amount <= tokensOwner[caller]
                      tokensOwner[caller] -= amount
                      if (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) <= eth.balance(this.address):
                          call caller with:
                             value (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) wei
                               gas 2300 * is_zero(value) wei
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              else:
                  require not 0 / 10 * 10^18 * tokensOwner[caller]
                  require totalSupply > 0
                  require totalSupply
                  if not dividendes:
                      require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
                      require amount <= totalSupply
                      totalSupply -= amount
                      if tokensOwner[caller] != amount:
                          stor3[caller] = block.number
                          require amount <= tokensOwner[caller]
                          tokensOwner[caller] -= amount
                          if (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) <= eth.balance(this.address):
                              call caller with:
                                 value (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) wei
                                   gas 2300 * is_zero(value) wei
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  else:
                      require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                      require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
                      require amount <= totalSupply
                      totalSupply -= amount
                      if 0 / totalSupply * dividendes / 100 / 10 * 10^18 > 0:
                          require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= dividendes
                          dividendes -= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                          require 0 / totalSupply * dividendes / 100 / 10 * 10^18 >= 0
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if tokensOwner[caller] != amount:
                          stor3[caller] = block.number
                          require amount <= tokensOwner[caller]
                          tokensOwner[caller] -= amount
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              ('eq', ('stor', ('map', ('mask_shl', 160, 0, 0, 'caller'), ('name', 'tokensOwner', 1))), ('param', 'amount'))
              stor3[caller] = 0
              tokensOwner[caller] = 0
      if (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) <= eth.balance(this.address):
          call caller with:
             value (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          log WithdrawTokens(
                address destination=((10 * 10^6 * amount) - (30 * 10^6 * amount / 100)),
                uint256 amount=caller)
      else:
          call caller with:
             value eth.balance(this.address) wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          log WithdrawTokens(
                address destination=eth.balance(this.address),
                uint256 amount=caller)
      log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                         (30 * 10^6 * amount / 100),
      log 0x0: (30 * 10^6 * amount / 100)
      return 1
  if eth.balance(this.address):
      require totalSupply > 0
      require totalSupply
      if not eth.balance(this.address) / totalSupply:
          if amount <= 0:
              revert with 0, '0 tokens cannot be counted'
          if not tokensOwner[caller]:
              require amount <= totalSupply
              totalSupply -= amount
              if tokensOwner[caller] == amount:
                  stor3[caller] = 0
                  tokensOwner[caller] = 0
              else:
                  stor3[caller] = block.number
                  require amount <= tokensOwner[caller]
                  tokensOwner[caller] -= amount
              if 0 <= eth.balance(this.address):
                  call caller with:
                       gas 2300 wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  log WithdrawTokens(
                        address destination=0,
                        uint256 amount=caller)
              else:
                  call caller with:
                     value eth.balance(this.address) wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  log WithdrawTokens(
                        address destination=eth.balance(this.address),
                        uint256 amount=caller)
              log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                 0,
              log 0x0: 0
              return 1
          require 10 * 10^18 * tokensOwner[caller] / tokensOwner[caller] == 10 * 10^18
          if 10 * 10^18 * tokensOwner[caller]:
              if not stor3[caller]:
                  if 10 * 10^18 * tokensOwner[caller]:
                      require not 0 / 10 * 10^18 * tokensOwner[caller]
                      require totalSupply > 0
                      require totalSupply
                      if dividendes:
                          require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                      else:
                  else:
                      require totalSupply > 0
                      require totalSupply
                      if not dividendes:
                          require amount <= totalSupply
                      else:
                          require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
              else:
                  require stor3[caller] <= block.number
                  if block.number - stor3[caller] / 6000 <= 100:
                      if not 10 * 10^18 * tokensOwner[caller]:
                          require totalSupply > 0
                          require totalSupply
                          if dividendes:
                              require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                      else:
                          require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == block.number - stor3[caller] / 6000
                          require totalSupply > 0
                          require totalSupply
                          if dividendes:
                              require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply
                  else:
                      if not 10 * 10^18 * tokensOwner[caller]:
                          require totalSupply > 0
                          require totalSupply
                          if dividendes:
                              require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                      else:
                          require 1000 * 10^18 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == 100
                          require totalSupply > 0
                          require totalSupply
                          if dividendes:
                              require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 1000 * 10^18 * tokensOwner[caller] / totalSupply
          else:
              if not dividendes:
                  require amount <= totalSupply
                  totalSupply -= amount
                  if tokensOwner[caller] == amount:
                      stor3[caller] = 0
                      tokensOwner[caller] = 0
                      if 0 <= eth.balance(this.address):
                          call caller with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log WithdrawTokens(
                                address destination=0,
                                uint256 amount=caller)
                      else:
                          call caller with:
                             value eth.balance(this.address) wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log WithdrawTokens(
                                address destination=eth.balance(this.address),
                                uint256 amount=caller)
                      log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                         0,
                      log 0x0: 0
                      return 1
                  stor3[caller] = block.number
                  require amount <= tokensOwner[caller]
                  tokensOwner[caller] -= amount
                  if 0 <= eth.balance(this.address):
                      call caller with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log WithdrawTokens(
                            address destination=0,
                            uint256 amount=caller)
                      log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                         0,
                      log 0x0: 0
                      return 1
                  call caller with:
                     value eth.balance(this.address) wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  log WithdrawTokens(
                        address destination=eth.balance(this.address),
                        uint256 amount=caller)
                  log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                     0,
                  log 0x0: 0
              else:
                  require not 0 / dividendes
                  require amount <= totalSupply
                  totalSupply -= amount
                  if tokensOwner[caller] == amount:
                      stor3[caller] = 0
                      tokensOwner[caller] = 0
                      if 0 <= eth.balance(this.address):
                          call caller with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log WithdrawTokens(
                                address destination=0,
                                uint256 amount=caller)
                      else:
                          call caller with:
                             value eth.balance(this.address) wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log WithdrawTokens(
                                address destination=eth.balance(this.address),
                                uint256 amount=caller)
                      log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                         0,
                      log 0x0: 0
                      return 1
                  stor3[caller] = block.number
                  require amount <= tokensOwner[caller]
                  tokensOwner[caller] -= amount
                  if 0 > eth.balance(this.address):
                      call caller with:
                         value eth.balance(this.address) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      call caller with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log WithdrawTokens(
                            address destination=0,
                            uint256 amount=caller)
                      log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                         0,
                      log 0x0: 0
      else:
          require 4 * eth.balance(this.address) / totalSupply / eth.balance(this.address) / totalSupply == 4
          if amount <= 0:
              revert with 0, '0 tokens cannot be counted'
          if not 4 * eth.balance(this.address) / totalSupply / 3:
              if not tokensOwner[caller]:
                  require amount <= totalSupply
                  totalSupply -= amount
                  if tokensOwner[caller] == amount:
                      stor3[caller] = 0
                      tokensOwner[caller] = 0
                  else:
                      stor3[caller] = block.number
                      require amount <= tokensOwner[caller]
                      tokensOwner[caller] -= amount
                  if 0 <= eth.balance(this.address):
                      call caller with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log WithdrawTokens(
                            address destination=0,
                            uint256 amount=caller)
                  else:
                      call caller with:
                         value eth.balance(this.address) wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log WithdrawTokens(
                            address destination=eth.balance(this.address),
                            uint256 amount=caller)
                  log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                     0,
                  log 0x0: 0
                  return 1
              require 10 * 10^18 * tokensOwner[caller] / tokensOwner[caller] == 10 * 10^18
              if 10 * 10^18 * tokensOwner[caller]:
                  if not stor3[caller]:
                      if not 10 * 10^18 * tokensOwner[caller]:
                          require totalSupply > 0
                          require totalSupply
                          if dividendes:
                              require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                          else:
                      else:
                          require not 0 / 10 * 10^18 * tokensOwner[caller]
                          require totalSupply > 0
                          require totalSupply
                          if dividendes:
                              require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                  else:
                      require stor3[caller] <= block.number
                      if block.number - stor3[caller] / 6000 <= 100:
                          if not 10 * 10^18 * tokensOwner[caller]:
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                          else:
                              require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == block.number - stor3[caller] / 6000
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply
                      else:
                          if not 10 * 10^18 * tokensOwner[caller]:
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                          else:
                              require 1000 * 10^18 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == 100
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 1000 * 10^18 * tokensOwner[caller] / totalSupply
              else:
                  if dividendes:
                      require not 0 / dividendes
                      require amount <= totalSupply
                      totalSupply -= amount
                      if tokensOwner[caller] != amount:
                          stor3[caller] = block.number
                          require amount <= tokensOwner[caller]
                          tokensOwner[caller] -= amount
                          if 0 <= eth.balance(this.address):
                              call caller with:
                                   gas 2300 wei
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      stor3[caller] = 0
                      tokensOwner[caller] = 0
                      if 0 <= eth.balance(this.address):
                          call caller with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log WithdrawTokens(
                                address destination=0,
                                uint256 amount=caller)
                      else:
                          call caller with:
                             value eth.balance(this.address) wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log WithdrawTokens(
                                address destination=eth.balance(this.address),
                                uint256 amount=caller)
                      log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                         0,
                      log 0x0: 0
                      return 1
                  require amount <= totalSupply
                  totalSupply -= amount
                  if tokensOwner[caller] == amount:
                      stor3[caller] = 0
                      tokensOwner[caller] = 0
                      if 0 <= eth.balance(this.address):
                          call caller with:
                               gas 2300 wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log WithdrawTokens(
                                address destination=0,
                                uint256 amount=caller)
                      else:
                          call caller with:
                             value eth.balance(this.address) wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log WithdrawTokens(
                                address destination=eth.balance(this.address),
                                uint256 amount=caller)
                      log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                         0,
                      log 0x0: 0
                      return 1
                  stor3[caller] = block.number
                  require amount <= tokensOwner[caller]
                  tokensOwner[caller] -= amount
                  if 0 > eth.balance(this.address):
                      call caller with:
                         value eth.balance(this.address) wei
                           gas 2300 * is_zero(value) wei
                  else:
                      call caller with:
                           gas 2300 wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log WithdrawTokens(
                            address destination=0,
                            uint256 amount=caller)
                      log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                         0,
                      log 0x0: 0
          else:
              require amount * 4 * eth.balance(this.address) / totalSupply / 3 / 4 * eth.balance(this.address) / totalSupply / 3 == amount
              if not amount * 4 * eth.balance(this.address) / totalSupply / 3:
                  if not tokensOwner[caller]:
                      require 0 <= amount * 4 * eth.balance(this.address) / totalSupply / 3
                      require amount <= totalSupply
                      totalSupply -= amount
                      if tokensOwner[caller] == amount:
                          stor3[caller] = 0
                          tokensOwner[caller] = 0
                      else:
                          stor3[caller] = block.number
                          require amount <= tokensOwner[caller]
                          tokensOwner[caller] -= amount
                  else:
                      require 10 * 10^18 * tokensOwner[caller] / tokensOwner[caller] == 10 * 10^18
                      if 10 * 10^18 * tokensOwner[caller]:
                          if not stor3[caller]:
                              if 10 * 10^18 * tokensOwner[caller]:
                                  require not 0 / 10 * 10^18 * tokensOwner[caller]
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                              require 0 <= amount * 4 * eth.balance(this.address) / totalSupply / 3
                          else:
                              require stor3[caller] <= block.number
                              if block.number - stor3[caller] / 6000 <= 100:
                                  if not 10 * 10^18 * tokensOwner[caller]:
                                      require totalSupply > 0
                                      require totalSupply
                                      if dividendes:
                                          require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                                  else:
                                      require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == block.number - stor3[caller] / 6000
                                      require totalSupply > 0
                                      require totalSupply
                                      if dividendes:
                                          require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply
                              else:
                                  if not 10 * 10^18 * tokensOwner[caller]:
                                      require totalSupply > 0
                                      require totalSupply
                                      if dividendes:
                                          require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                                  else:
                                      require 1000 * 10^18 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == 100
                                      require totalSupply > 0
                                      require totalSupply
                                      if dividendes:
                                          require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 1000 * 10^18 * tokensOwner[caller] / totalSupply
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if not dividendes:
                          require 0 <= amount * 4 * eth.balance(this.address) / totalSupply / 3
                          require amount <= totalSupply
                          totalSupply -= amount
                          if tokensOwner[caller] != amount:
                              stor3[caller] = block.number
                              require amount <= tokensOwner[caller]
                              tokensOwner[caller] -= amount
                              if amount * 4 * eth.balance(this.address) / totalSupply / 3 <= eth.balance(this.address):
                                  call caller with:
                                     value amount * 4 * eth.balance(this.address) / totalSupply / 3 wei
                                       gas 2300 * is_zero(value) wei
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          require not 0 / dividendes
                          require 0 <= amount * 4 * eth.balance(this.address) / totalSupply / 3
                          require amount <= totalSupply
                          totalSupply -= amount
                          if tokensOwner[caller] != amount:
                              stor3[caller] = block.number
                              require amount <= tokensOwner[caller]
                              tokensOwner[caller] -= amount
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      ('eq', ('stor', ('map', ('mask_shl', 160, 0, 0, 'caller'), ('name', 'tokensOwner', 1))), ('param', 'amount'))
                      stor3[caller] = 0
                      tokensOwner[caller] = 0
                  if amount * 4 * eth.balance(this.address) / totalSupply / 3 <= eth.balance(this.address):
                      call caller with:
                         value amount * 4 * eth.balance(this.address) / totalSupply / 3 wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log WithdrawTokens(
                            address destination=(amount * 4 * eth.balance(this.address) / totalSupply / 3),
                            uint256 amount=caller)
                  else:
                      call caller with:
                         value eth.balance(this.address) wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log WithdrawTokens(
                            address destination=eth.balance(this.address),
                            uint256 amount=caller)
                  log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                     0,
                  log 0x0: 0
                  return 1
              require 3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / amount * 4 * eth.balance(this.address) / totalSupply / 3 == 3
              if not tokensOwner[caller]:
                  require 3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100 <= amount * 4 * eth.balance(this.address) / totalSupply / 3
                  require amount <= totalSupply
                  totalSupply -= amount
                  if tokensOwner[caller] == amount:
                      stor3[caller] = 0
                      tokensOwner[caller] = 0
                  else:
                      stor3[caller] = block.number
                      require amount <= tokensOwner[caller]
                      tokensOwner[caller] -= amount
                  if (amount * 4 * eth.balance(this.address) / totalSupply / 3) - (3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100) <= eth.balance(this.address):
                      call caller with:
                         value (amount * 4 * eth.balance(this.address) / totalSupply / 3) - (3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100) wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log WithdrawTokens(
                            address destination=((amount * 4 * eth.balance(this.address) / totalSupply / 3) - (3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100)),
                            uint256 amount=caller)
                  else:
                      call caller with:
                         value eth.balance(this.address) wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log WithdrawTokens(
                            address destination=eth.balance(this.address),
                            uint256 amount=caller)
                  log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                     (3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100),
                  log 0x0: (3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100)
                  return 1
              require 10 * 10^18 * tokensOwner[caller] / tokensOwner[caller] == 10 * 10^18
              if 10 * 10^18 * tokensOwner[caller]:
                  if not stor3[caller]:
                      if not 10 * 10^18 * tokensOwner[caller]:
                          require totalSupply > 0
                          require totalSupply
                          if dividendes:
                              require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                          require 3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100 <= amount * 4 * eth.balance(this.address) / totalSupply / 3
                      else:
                          require not 0 / 10 * 10^18 * tokensOwner[caller]
                          require totalSupply > 0
                          require totalSupply
                          if not dividendes:
                              require 3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100 <= amount * 4 * eth.balance(this.address) / totalSupply / 3
                          else:
                              require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                  else:
                      require stor3[caller] <= block.number
                      if block.number - stor3[caller] / 6000 <= 100:
                          if not 10 * 10^18 * tokensOwner[caller]:
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                          else:
                              require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == block.number - stor3[caller] / 6000
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply
                      else:
                          if not 10 * 10^18 * tokensOwner[caller]:
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                          else:
                              require 1000 * 10^18 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == 100
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 1000 * 10^18 * tokensOwner[caller] / totalSupply
              else:
                  if not dividendes:
                      require 3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100 <= amount * 4 * eth.balance(this.address) / totalSupply / 3
                      require amount <= totalSupply
                      totalSupply -= amount
                      if tokensOwner[caller] != amount:
                          stor3[caller] = block.number
                          require amount <= tokensOwner[caller]
                          tokensOwner[caller] -= amount
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      stor3[caller] = 0
                      tokensOwner[caller] = 0
                      if (amount * 4 * eth.balance(this.address) / totalSupply / 3) - (3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100) <= eth.balance(this.address):
                          call caller with:
                             value (amount * 4 * eth.balance(this.address) / totalSupply / 3) - (3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100) wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log WithdrawTokens(
                                address destination=((amount * 4 * eth.balance(this.address) / totalSupply / 3) - (3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100)),
                                uint256 amount=caller)
                      else:
                          call caller with:
                             value eth.balance(this.address) wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log WithdrawTokens(
                                address destination=eth.balance(this.address),
                                uint256 amount=caller)
                      log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                         (3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100),
                      log 0x0: (3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100)
                      return 1
                  require not 0 / dividendes
                  require 3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100 <= amount * 4 * eth.balance(this.address) / totalSupply / 3
                  require amount <= totalSupply
                  totalSupply -= amount
                  if tokensOwner[caller] != amount:
                      stor3[caller] = block.number
                      require amount <= tokensOwner[caller]
                      tokensOwner[caller] -= amount
                  else:
                      stor3[caller] = 0
                      tokensOwner[caller] = 0
                      if (amount * 4 * eth.balance(this.address) / totalSupply / 3) - (3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100) <= eth.balance(this.address):
                          call caller with:
                             value (amount * 4 * eth.balance(this.address) / totalSupply / 3) - (3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100) wei
                               gas 2300 * is_zero(value) wei
                          if not ext_call.success:
                              revert with ext_call.return_data[0 len return_data.size]
                          log WithdrawTokens(
                                address destination=((amount * 4 * eth.balance(this.address) / totalSupply / 3) - (3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100)),
                                uint256 amount=caller)
                          log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                             (3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100),
                          log 0x0: (3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100)
                          return 1
                      call caller with:
                         value eth.balance(this.address) wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log WithdrawTokens(
                            address destination=eth.balance(this.address),
                            uint256 amount=caller)
                      log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                         (3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100),
                      log 0x0: (3 * amount * 4 * eth.balance(this.address) / totalSupply / 3 / 100)
  else:
      if amount <= 0:
          revert with 0, '0 tokens cannot be counted'
      require 10 * 10^6 * amount / 10 * 10^6 == amount
      if not 10 * 10^6 * amount:
          if not tokensOwner[caller]:
              require 0 <= 10 * 10^6 * amount
              require amount <= totalSupply
              totalSupply -= amount
              if tokensOwner[caller] == amount:
                  stor3[caller] = 0
                  tokensOwner[caller] = 0
              else:
                  stor3[caller] = block.number
                  require amount <= tokensOwner[caller]
                  tokensOwner[caller] -= amount
          else:
              require 10 * 10^18 * tokensOwner[caller] / tokensOwner[caller] == 10 * 10^18
              if not 10 * 10^18 * tokensOwner[caller]:
                  if dividendes:
                      require not 0 / dividendes
                  require 0 <= 10 * 10^6 * amount
                  require amount <= totalSupply
                  totalSupply -= amount
                  if tokensOwner[caller] == amount:
                      stor3[caller] = 0
                      tokensOwner[caller] = 0
                  else:
                      stor3[caller] = block.number
                      require amount <= tokensOwner[caller]
                      tokensOwner[caller] -= amount
              else:
                  if stor3[caller]:
                      require stor3[caller] <= block.number
                      if block.number - stor3[caller] / 6000 > 100:
                          if 10 * 10^18 * tokensOwner[caller]:
                              require 1000 * 10^18 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == 100
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 1000 * 10^18 * tokensOwner[caller] / totalSupply
                                  require 0 <= 10 * 10^6 * amount
                                  require amount <= totalSupply
                              else:
                                  require 0 <= 10 * 10^6 * amount
                                  require amount <= totalSupply
                                  totalSupply -= amount
                          else:
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                              require 0 <= 10 * 10^6 * amount
                              require amount <= totalSupply
                              totalSupply -= amount
                      else:
                          if 10 * 10^18 * tokensOwner[caller]:
                              require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == block.number - stor3[caller] / 6000
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply
                              require 0 <= 10 * 10^6 * amount
                              require amount <= totalSupply
                              totalSupply -= amount
                          else:
                              require totalSupply > 0
                              require totalSupply
                              if dividendes:
                                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                                  require 0 <= 10 * 10^6 * amount
                                  require amount <= totalSupply
                                  totalSupply -= amount
                                  if 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= 0:
                              else:
                                  require 0 <= 10 * 10^6 * amount
                                  require amount <= totalSupply
                                  totalSupply -= amount
                                  if tokensOwner[caller] != amount:
                                      stor3[caller] = block.number
                                  else:
                                      stor3[caller] = 0
                                      tokensOwner[caller] = 0
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  if not 10 * 10^18 * tokensOwner[caller]:
                      require totalSupply > 0
                      require totalSupply
                      if not dividendes:
                          require 0 <= 10 * 10^6 * amount
                          require amount <= totalSupply
                          totalSupply -= amount
                          if tokensOwner[caller] == amount:
                              stor3[caller] = 0
                              tokensOwner[caller] = 0
                              if 10 * 10^6 * amount <= eth.balance(this.address):
                                  call caller with:
                                     value 10 * 10^6 * amount wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log WithdrawTokens(
                                        address destination=(10 * 10^6 * amount),
                                        uint256 amount=caller)
                              else:
                                  call caller with:
                                     value eth.balance(this.address) wei
                                       gas 2300 * is_zero(value) wei
                                  if not ext_call.success:
                                      revert with ext_call.return_data[0 len return_data.size]
                                  log WithdrawTokens(
                                        address destination=eth.balance(this.address),
                                        uint256 amount=caller)
                              log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                                 0,
                              log 0x0: 0
                              return 1
                          stor3[caller] = block.number
                          require amount <= tokensOwner[caller]
                          tokensOwner[caller] -= amount
                          if 10 * 10^6 * amount > eth.balance(this.address):
                              call caller with:
                                 value eth.balance(this.address) wei
                                   gas 2300 * is_zero(value) wei
                          else:
                              call caller with:
                                 value 10 * 10^6 * amount wei
                                   gas 2300 * is_zero(value) wei
                              if not ext_call.success:
                                  revert with ext_call.return_data[0 len return_data.size]
                              log WithdrawTokens(
                                    address destination=(10 * 10^6 * amount),
                                    uint256 amount=caller)
                              log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                                 0,
                              log 0x0: 0
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                      require 0 <= 10 * 10^6 * amount
                      require amount <= totalSupply
                      totalSupply -= amount
                      if 0 / totalSupply * dividendes / 100 / 10 * 10^18 > 0:
                          require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= dividendes
                          dividendes -= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                          require (0 / totalSupply * dividendes / 100 / 10 * 10^18) + (10 * 10^6 * amount) >= 10 * 10^6 * amount
                          log WithdrawDividendes(
                                address customerAddress=(0 / totalSupply * dividendes / 100 / 10 * 10^18),
                                uint256 dividendesAmount=caller)
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      if tokensOwner[caller] != amount:
                          stor3[caller] = block.number
                          require amount <= tokensOwner[caller]
                          tokensOwner[caller] -= amount
                          if 10 * 10^6 * amount <= eth.balance(this.address):
                              call caller with:
                                 value 10 * 10^6 * amount wei
                                   gas 2300 * is_zero(value) wei
                          ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  else:
                      require not 0 / 10 * 10^18 * tokensOwner[caller]
                      require totalSupply > 0
                      require totalSupply
                      if not dividendes:
                          require 0 <= 10 * 10^6 * amount
                          require amount <= totalSupply
                          totalSupply -= amount
                          if tokensOwner[caller] != amount:
                              stor3[caller] = block.number
                              require amount <= tokensOwner[caller]
                              tokensOwner[caller] -= amount
                              if 10 * 10^6 * amount <= eth.balance(this.address):
                                  call caller with:
                                     value 10 * 10^6 * amount wei
                                       gas 2300 * is_zero(value) wei
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                      else:
                          require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                          require 0 <= 10 * 10^6 * amount
                          require amount <= totalSupply
                          totalSupply -= amount
                          if 0 / totalSupply * dividendes / 100 / 10 * 10^18 > 0:
                              require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= dividendes
                              dividendes -= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                              require (0 / totalSupply * dividendes / 100 / 10 * 10^18) + (10 * 10^6 * amount) >= 10 * 10^6 * amount
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                          if tokensOwner[caller] != amount:
                              stor3[caller] = block.number
                              require amount <= tokensOwner[caller]
                              tokensOwner[caller] -= amount
                              ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  ('eq', ('stor', ('map', ('mask_shl', 160, 0, 0, 'caller'), ('name', 'tokensOwner', 1))), ('param', 'amount'))
                  stor3[caller] = 0
                  tokensOwner[caller] = 0
          if 10 * 10^6 * amount <= eth.balance(this.address):
              call caller with:
                 value 10 * 10^6 * amount wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log WithdrawTokens(
                    address destination=(10 * 10^6 * amount),
                    uint256 amount=caller)
          else:
              call caller with:
                 value eth.balance(this.address) wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log WithdrawTokens(
                    address destination=eth.balance(this.address),
                    uint256 amount=caller)
          log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                             0,
          log 0x0: 0
          return 1
      require 30 * 10^6 * amount / 10 * 10^6 * amount == 3
      if not tokensOwner[caller]:
          require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
          require amount <= totalSupply
          totalSupply -= amount
          if tokensOwner[caller] == amount:
              stor3[caller] = 0
              tokensOwner[caller] = 0
          else:
              stor3[caller] = block.number
              require amount <= tokensOwner[caller]
              tokensOwner[caller] -= amount
          if (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) <= eth.balance(this.address):
              call caller with:
                 value (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log WithdrawTokens(
                    address destination=((10 * 10^6 * amount) - (30 * 10^6 * amount / 100)),
                    uint256 amount=caller)
          else:
              call caller with:
                 value eth.balance(this.address) wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log WithdrawTokens(
                    address destination=eth.balance(this.address),
                    uint256 amount=caller)
          log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                             (30 * 10^6 * amount / 100),
          log 0x0: (30 * 10^6 * amount / 100)
          return 1
      require 10 * 10^18 * tokensOwner[caller] / tokensOwner[caller] == 10 * 10^18
      if not 10 * 10^18 * tokensOwner[caller]:
          if dividendes:
              require not 0 / dividendes
          require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
          require amount <= totalSupply
          totalSupply -= amount
          if tokensOwner[caller] == amount:
              stor3[caller] = 0
              tokensOwner[caller] = 0
          else:
              stor3[caller] = block.number
              require amount <= tokensOwner[caller]
              tokensOwner[caller] -= amount
          if (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) <= eth.balance(this.address):
              call caller with:
                 value (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log WithdrawTokens(
                    address destination=((10 * 10^6 * amount) - (30 * 10^6 * amount / 100)),
                    uint256 amount=caller)
          else:
              call caller with:
                 value eth.balance(this.address) wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log WithdrawTokens(
                    address destination=eth.balance(this.address),
                    uint256 amount=caller)
          log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                             (30 * 10^6 * amount / 100),
          log 0x0: (30 * 10^6 * amount / 100)
          return 1
      if stor3[caller]:
          require stor3[caller] <= block.number
          if block.number - stor3[caller] / 6000 > 100:
              if not 10 * 10^18 * tokensOwner[caller]:
                  require totalSupply > 0
                  require totalSupply
                  if dividendes:
                      require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                      require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
                      require amount <= totalSupply
                  else:
                      require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
                      require amount <= totalSupply
                      totalSupply -= amount
              else:
                  require 1000 * 10^18 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == 100
                  require totalSupply > 0
                  require totalSupply
                  if dividendes:
                      require 1000 * 10^18 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 1000 * 10^18 * tokensOwner[caller] / totalSupply
                  require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
                  require amount <= totalSupply
          else:
              if 10 * 10^18 * tokensOwner[caller]:
                  require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / 10 * 10^18 * tokensOwner[caller] == block.number - stor3[caller] / 6000
                  require totalSupply > 0
                  require totalSupply
                  if dividendes:
                      require 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply * dividendes / dividendes == 10 * 10^18 * block.number - stor3[caller] / 6000 * tokensOwner[caller] / totalSupply
                      require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
                      require amount <= totalSupply
                  else:
                      require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
                      require amount <= totalSupply
                      totalSupply -= amount
              else:
                  require totalSupply > 0
                  require totalSupply
                  if dividendes:
                      require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                  require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
                  require amount <= totalSupply
                  totalSupply -= amount
      else:
          if not 10 * 10^18 * tokensOwner[caller]:
              require totalSupply > 0
              require totalSupply
              if not dividendes:
                  require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
                  require amount <= totalSupply
                  totalSupply -= amount
                  if tokensOwner[caller] != amount:
                      stor3[caller] = block.number
                      require amount <= tokensOwner[caller]
                      tokensOwner[caller] -= amount
                      if (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) <= eth.balance(this.address):
                          call caller with:
                             value (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) wei
                               gas 2300 * is_zero(value) wei
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              else:
                  require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
                  require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
                  require amount <= totalSupply
                  totalSupply -= amount
                  if 0 / totalSupply * dividendes / 100 / 10 * 10^18 > 0:
                      require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= dividendes
                      dividendes -= 0 / totalSupply * dividendes / 100 / 10 * 10^18
                      require 0 / totalSupply * dividendes / 100 / 10 * 10^18 >= 0
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
                  if tokensOwner[caller] != amount:
                      stor3[caller] = block.number
                      require amount <= tokensOwner[caller]
                      tokensOwner[caller] -= amount
                      ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              ('eq', ('stor', ('map', ('mask_shl', 160, 0, 0, 'caller'), ('name', 'tokensOwner', 1))), ('param', 'amount'))
              stor3[caller] = 0
              tokensOwner[caller] = 0
              if (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) <= eth.balance(this.address):
                  call caller with:
                     value (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  log WithdrawTokens(
                        address destination=((10 * 10^6 * amount) - (30 * 10^6 * amount / 100)),
                        uint256 amount=caller)
              else:
                  call caller with:
                     value eth.balance(this.address) wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  log WithdrawTokens(
                        address destination=eth.balance(this.address),
                        uint256 amount=caller)
              log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                 (30 * 10^6 * amount / 100),
              log 0x0: (30 * 10^6 * amount / 100)
              return 1
          require not 0 / 10 * 10^18 * tokensOwner[caller]
          require totalSupply > 0
          require totalSupply
          if not dividendes:
              require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
              require amount <= totalSupply
              totalSupply -= amount
              if tokensOwner[caller] != amount:
                  stor3[caller] = block.number
                  require amount <= tokensOwner[caller]
                  tokensOwner[caller] -= amount
                  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)
              stor3[caller] = 0
              tokensOwner[caller] = 0
              if (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) <= eth.balance(this.address):
                  call caller with:
                     value (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  log WithdrawTokens(
                        address destination=((10 * 10^6 * amount) - (30 * 10^6 * amount / 100)),
                        uint256 amount=caller)
              else:
                  call caller with:
                     value eth.balance(this.address) wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  log WithdrawTokens(
                        address destination=eth.balance(this.address),
                        uint256 amount=caller)
              log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                 (30 * 10^6 * amount / 100),
              log 0x0: (30 * 10^6 * amount / 100)
              return 1
          require 0 / totalSupply * dividendes / dividendes == 0 / totalSupply
          require 30 * 10^6 * amount / 100 <= 10 * 10^6 * amount
          require amount <= totalSupply
          totalSupply -= amount
          if 0 / totalSupply * dividendes / 100 / 10 * 10^18 > 0:
              require 0 / totalSupply * dividendes / 100 / 10 * 10^18 <= dividendes
              dividendes -= 0 / totalSupply * dividendes / 100 / 10 * 10^18
          else:
              if tokensOwner[caller] != amount:
                  stor3[caller] = block.number
                  require amount <= tokensOwner[caller]
                  tokensOwner[caller] -= amount
              else:
                  stor3[caller] = 0
                  tokensOwner[caller] = 0
                  if (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) <= eth.balance(this.address):
                      call caller with:
                         value (10 * 10^6 * amount) - (30 * 10^6 * amount / 100) wei
                           gas 2300 * is_zero(value) wei
                      if not ext_call.success:
                          revert with ext_call.return_data[0 len return_data.size]
                      log WithdrawTokens(
                            address destination=((10 * 10^6 * amount) - (30 * 10^6 * amount / 100)),
                            uint256 amount=caller)
                      log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                         (30 * 10^6 * amount / 100),
                      log 0x0: (30 * 10^6 * amount / 100)
                      return 1
                  call caller with:
                     value eth.balance(this.address) wei
                       gas 2300 * is_zero(value) wei
                  if not ext_call.success:
                      revert with ext_call.return_data[0 len return_data.size]
                  log WithdrawTokens(
                        address destination=eth.balance(this.address),
                        uint256 amount=caller)
                  log SendOnDividend(address customerAddress, uint256 dividendesAmount):
                                     (30 * 10^6 * amount / 100),
                  log 0x0: (30 * 10^6 * amount / 100)
  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)


