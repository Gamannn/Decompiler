# Palkeoramix decompiler. 

const getBalance = eth.balance(this.address)

def storage:
  stor0 is uint256 at storage 0
  stor1 is uint256 at storage 1
  stor2 is address at storage 2
  stor3 is address at storage 3

#
#  Regular functions
#

def _fallback(?) payable: # default function
  stop

def getTokenBalance(): # not payable
  require ext_code.size(stor3)
  call stor3.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  return ext_call.return_data[0]

def calculateTrade(uint256 rt, uint256 rs, uint256 bs): # not payable
  if not stor0:
      if not stor1:
          if rt:
              if (0 / rt) + stor1 >= stor1:
                  if (0 / rt) + stor1:
                      return (0 / (0 / rt) + stor1)
      else:
          if rt * stor1 / stor1 == rt:
              if rt * stor1 >= 0:
                  if rt:
                      if (rt * stor1 / rt) + stor1 >= stor1:
                          if (rt * stor1 / rt) + stor1:
                              return (0 / (rt * stor1 / rt) + stor1)
  else:
      if bs * stor0 / stor0 == bs:
          if not stor0:
              if not stor1:
                  if rt:
                      if (0 / rt) + stor1 >= stor1:
                          if (0 / rt) + stor1:
                              return (bs * stor0 / (0 / rt) + stor1)
              else:
                  if rt * stor1 / stor1 == rt:
                      if rt * stor1 >= 0:
                          if rt:
                              if (rt * stor1 / rt) + stor1 >= stor1:
                                  if (rt * stor1 / rt) + stor1:
                                      return (bs * stor0 / (rt * stor1 / rt) + stor1)
          else:
              if rs * stor0 / stor0 == rs:
                  if not stor1:
                      if rs * stor0 >= rs * stor0:
                          if rt:
                              if (rs * stor0 / rt) + stor1 >= stor1:
                                  if (rs * stor0 / rt) + stor1:
                                      return (bs * stor0 / (rs * stor0 / rt) + stor1)
                  else:
                      if rt * stor1 / stor1 == rt:
                          if (rt * stor1) + (rs * stor0) >= rs * stor0:
                              if rt:
                                  if ((rt * stor1) + (rs * stor0) / rt) + stor1 >= stor1:
                                      if ((rt * stor1) + (rs * stor0) / rt) + stor1:
                                          return (bs * stor0 / ((rt * stor1) + (rs * stor0) / rt) + stor1)
  revert

def calculateTokenBuySimple(uint256 eth): # not payable
  require ext_code.size(stor3)
  call stor3.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not stor0:
      if not stor1:
          if eth:
              if (0 / eth) + stor1 >= stor1:
                  if (0 / eth) + stor1:
                      return (0 / (0 / eth) + stor1)
      else:
          if eth * stor1 / stor1 == eth:
              if eth * stor1 >= 0:
                  if eth:
                      if (eth * stor1 / eth) + stor1 >= stor1:
                          if (eth * stor1 / eth) + stor1:
                              return (0 / (eth * stor1 / eth) + stor1)
  else:
      if ext_call.return_data[0] * stor0 / stor0 == ext_call.return_data[0]:
          if not stor0:
              if not stor1:
                  if eth:
                      if (0 / eth) + stor1 >= stor1:
                          if (0 / eth) + stor1:
                              return (ext_call.return_data[0] * stor0 / (0 / eth) + stor1)
              else:
                  if eth * stor1 / stor1 == eth:
                      if eth * stor1 >= 0:
                          if eth:
                              if (eth * stor1 / eth) + stor1 >= stor1:
                                  if (eth * stor1 / eth) + stor1:
                                      return (ext_call.return_data[0] * stor0 / (eth * stor1 / eth) + stor1)
          else:
              if eth.balance(this.address) * stor0 / stor0 == eth.balance(this.address):
                  if not stor1:
                      if eth.balance(this.address) * stor0 >= eth.balance(this.address) * stor0:
                          if eth:
                              if (eth.balance(this.address) * stor0 / eth) + stor1 >= stor1:
                                  if (eth.balance(this.address) * stor0 / eth) + stor1:
                                      return (ext_call.return_data[0] * stor0 / (eth.balance(this.address) * stor0 / eth) + stor1)
                  else:
                      if eth * stor1 / stor1 == eth:
                          if (eth * stor1) + (eth.balance(this.address) * stor0) >= eth.balance(this.address) * stor0:
                              if eth:
                                  if ((eth * stor1) + (eth.balance(this.address) * stor0) / eth) + stor1 >= stor1:
                                      if ((eth * stor1) + (eth.balance(this.address) * stor0) / eth) + stor1:
                                          return (ext_call.return_data[0] * stor0 / ((eth * stor1) + (eth.balance(this.address) * stor0) / eth) + stor1)
  revert

def calculateTokenBuy(uint256 eth, uint256 contractBalance): # not payable
  require ext_code.size(stor3)
  call stor3.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not stor0:
      if not stor1:
          if eth:
              if (0 / eth) + stor1 >= stor1:
                  if (0 / eth) + stor1:
                      return (0 / (0 / eth) + stor1)
      else:
          if eth * stor1 / stor1 == eth:
              if eth * stor1 >= 0:
                  if eth:
                      if (eth * stor1 / eth) + stor1 >= stor1:
                          if (eth * stor1 / eth) + stor1:
                              return (0 / (eth * stor1 / eth) + stor1)
  else:
      if ext_call.return_data[0] * stor0 / stor0 == ext_call.return_data[0]:
          if not stor0:
              if not stor1:
                  if eth:
                      if (0 / eth) + stor1 >= stor1:
                          if (0 / eth) + stor1:
                              return (ext_call.return_data[0] * stor0 / (0 / eth) + stor1)
              else:
                  if eth * stor1 / stor1 == eth:
                      if eth * stor1 >= 0:
                          if eth:
                              if (eth * stor1 / eth) + stor1 >= stor1:
                                  if (eth * stor1 / eth) + stor1:
                                      return (ext_call.return_data[0] * stor0 / (eth * stor1 / eth) + stor1)
          else:
              if contractBalance * stor0 / stor0 == contractBalance:
                  if not stor1:
                      if contractBalance * stor0 >= contractBalance * stor0:
                          if eth:
                              if (contractBalance * stor0 / eth) + stor1 >= stor1:
                                  if (contractBalance * stor0 / eth) + stor1:
                                      return (ext_call.return_data[0] * stor0 / (contractBalance * stor0 / eth) + stor1)
                  else:
                      if eth * stor1 / stor1 == eth:
                          if (eth * stor1) + (contractBalance * stor0) >= contractBalance * stor0:
                              if eth:
                                  if ((eth * stor1) + (contractBalance * stor0) / eth) + stor1 >= stor1:
                                      if ((eth * stor1) + (contractBalance * stor0) / eth) + stor1:
                                          return (ext_call.return_data[0] * stor0 / ((eth * stor1) + (contractBalance * stor0) / eth) + stor1)
  revert

def calculateTokenSell(uint256 tokens): # not payable
  require ext_code.size(stor3)
  call stor3.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not stor0:
      if not stor1:
          if tokens:
              if (0 / tokens) + stor1 >= stor1:
                  if (0 / tokens) + stor1:
                      return (0 / (0 / tokens) + stor1)
      else:
          if tokens * stor1 / stor1 == tokens:
              if tokens * stor1 >= 0:
                  if tokens:
                      if (tokens * stor1 / tokens) + stor1 >= stor1:
                          if (tokens * stor1 / tokens) + stor1:
                              return (0 / (tokens * stor1 / tokens) + stor1)
  else:
      if eth.balance(this.address) * stor0 / stor0 == eth.balance(this.address):
          if not stor0:
              if not stor1:
                  if tokens:
                      if (0 / tokens) + stor1 >= stor1:
                          if (0 / tokens) + stor1:
                              return (eth.balance(this.address) * stor0 / (0 / tokens) + stor1)
              else:
                  if tokens * stor1 / stor1 == tokens:
                      if tokens * stor1 >= 0:
                          if tokens:
                              if (tokens * stor1 / tokens) + stor1 >= stor1:
                                  if (tokens * stor1 / tokens) + stor1:
                                      return (eth.balance(this.address) * stor0 / (tokens * stor1 / tokens) + stor1)
          else:
              if ext_call.return_data[0] * stor0 / stor0 == ext_call.return_data[0]:
                  if not stor1:
                      if ext_call.return_data[0] * stor0 >= ext_call.return_data[0] * stor0:
                          if tokens:
                              if (ext_call.return_data[0] * stor0 / tokens) + stor1 >= stor1:
                                  if (ext_call.return_data[0] * stor0 / tokens) + stor1:
                                      return (eth.balance(this.address) * stor0 / (ext_call.return_data[0] * stor0 / tokens) + stor1)
                  else:
                      if tokens * stor1 / stor1 == tokens:
                          if (tokens * stor1) + (ext_call.return_data[0] * stor0) >= ext_call.return_data[0] * stor0:
                              if tokens:
                                  if ((tokens * stor1) + (ext_call.return_data[0] * stor0) / tokens) + stor1 >= stor1:
                                      if ((tokens * stor1) + (ext_call.return_data[0] * stor0) / tokens) + stor1:
                                          return (eth.balance(this.address) * stor0 / ((tokens * stor1) + (ext_call.return_data[0] * stor0) / tokens) + stor1)
  revert

def buyTokens() payable: 
  require ext_code.size(stor3)
  call stor3.activated() with:
       gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0]
  require call.value <= eth.balance(this.address)
  require ext_code.size(stor3)
  call stor3.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not stor0:
      if not stor1:
          require call.value
          require (0 / call.value) + stor1 >= stor1
          require (0 / call.value) + stor1
          require ext_code.size(stor3)
          call stor3.transfer(address recipient, uint256 amount) with:
               gas gas_remaining wei
              args caller, 0 / (0 / call.value) + stor1
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          log BoughtToken(
                uint256 tokens=0 / (0 / call.value) + stor1,
                uint256 eth=call.value,
                address to=caller)
      else:
          require call.value * stor1 / stor1 == call.value
          require call.value * stor1 >= 0
          require call.value
          require (call.value * stor1 / call.value) + stor1 >= stor1
          require (call.value * stor1 / call.value) + stor1
          require ext_code.size(stor3)
          call stor3.transfer(address recipient, uint256 amount) with:
               gas gas_remaining wei
              args caller, 0 / (call.value * stor1 / call.value) + stor1
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          log BoughtToken(
                uint256 tokens=0 / (call.value * stor1 / call.value) + stor1,
                uint256 eth=call.value,
                address to=caller)
  else:
      require ext_call.return_data[0] * stor0 / stor0 == ext_call.return_data[0]
      if not stor0:
          if not stor1:
              require call.value
              require (0 / call.value) + stor1 >= stor1
              require (0 / call.value) + stor1
              require ext_code.size(stor3)
              call stor3.transfer(address recipient, uint256 amount) with:
                   gas gas_remaining wei
                  args caller, ext_call.return_data[0] * stor0 / (0 / call.value) + stor1
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              log BoughtToken(
                    uint256 tokens=ext_call.return_data[0] * stor0 / (0 / call.value) + stor1,
                    uint256 eth=call.value,
                    address to=caller)
          else:
              require call.value * stor1 / stor1 == call.value
              require call.value * stor1 >= 0
              require call.value
              require (call.value * stor1 / call.value) + stor1 >= stor1
              require (call.value * stor1 / call.value) + stor1
              require ext_code.size(stor3)
              call stor3.transfer(address recipient, uint256 amount) with:
                   gas gas_remaining wei
                  args caller, ext_call.return_data[0] * stor0 / (call.value * stor1 / call.value) + stor1
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              log BoughtToken(
                    uint256 tokens=ext_call.return_data[0] * stor0 / (call.value * stor1 / call.value) + stor1,
                    uint256 eth=call.value,
                    address to=caller)
      else:
          require (eth.balance(this.address) * stor0) - (call.value * stor0) / stor0 == eth.balance(this.address) - call.value
          if not stor1:
              require call.value
              require ((eth.balance(this.address) * stor0) - (call.value * stor0) / call.value) + stor1 >= stor1
              require ((eth.balance(this.address) * stor0) - (call.value * stor0) / call.value) + stor1
              require ext_code.size(stor3)
              call stor3.transfer(address recipient, uint256 amount) with:
                   gas gas_remaining wei
                  args caller, ext_call.return_data[0] * stor0 / ((eth.balance(this.address) * stor0) - (call.value * stor0) / call.value) + stor1
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              log BoughtToken(
                    uint256 tokens=ext_call.return_data[0] * stor0 / ((eth.balance(this.address) * stor0) - (call.value * stor0) / call.value) + stor1,
                    uint256 eth=call.value,
                    address to=caller)
          else:
              require call.value * stor1 / stor1 == call.value
              require call.value * stor1 >= 0
              require call.value
              require ((call.value * stor1) + (eth.balance(this.address) * stor0) - (call.value * stor0) / call.value) + stor1 >= stor1
              require ((call.value * stor1) + (eth.balance(this.address) * stor0) - (call.value * stor0) / call.value) + stor1
              require ext_code.size(stor3)
              call stor3.transfer(address recipient, uint256 amount) with:
                   gas gas_remaining wei
                  args caller, ext_call.return_data[0] * stor0 / ((call.value * stor1) + (eth.balance(this.address) * stor0) - (call.value * stor0) / call.value) + stor1
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              log BoughtToken(
                    uint256 tokens=ext_call.return_data[0] * stor0 / ((call.value * stor1) + (eth.balance(this.address) * stor0) - (call.value * stor0) / call.value) + stor1,
                    uint256 eth=call.value,
                    address to=caller)

def receiveApproval(address _from, uint256 _value, address _token, bytes _extraData): # not payable
  require ext_code.size(stor3)
  call stor3.activated() with:
       gas gas_remaining wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0]
  require caller == stor2
  require ext_code.size(stor3)
  call stor3.balanceOf(address account) with:
       gas gas_remaining wei
      args this.address
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  if not stor0:
      if not stor1:
          require _value
          require (0 / _value) + stor1 >= stor1
          require (0 / _value) + stor1
          require ext_code.size(stor3)
          call stor3.transferFrom(address sender, address recipient, uint256 amount) with:
               gas gas_remaining wei
              args address(_from), this.address, _value
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          call _from with:
             value 0 / (0 / _value) + stor1 wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          log SoldToken(
                uint256 tokens=_value,
                uint256 eth=0 / (0 / _value) + stor1,
                address to=_from)
      else:
          require _value * stor1 / stor1 == _value
          require _value * stor1 >= 0
          require _value
          require (_value * stor1 / _value) + stor1 >= stor1
          require (_value * stor1 / _value) + stor1
          require ext_code.size(stor3)
          call stor3.transferFrom(address sender, address recipient, uint256 amount) with:
               gas gas_remaining wei
              args address(_from), this.address, _value
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          require return_data.size >= 32
          call _from with:
             value 0 / (_value * stor1 / _value) + stor1 wei
               gas 2300 * is_zero(value) wei
          if not ext_call.success:
              revert with ext_call.return_data[0 len return_data.size]
          log SoldToken(
                uint256 tokens=_value,
                uint256 eth=0 / (_value * stor1 / _value) + stor1,
                address to=_from)
  else:
      require eth.balance(this.address) * stor0 / stor0 == eth.balance(this.address)
      if not stor0:
          if not stor1:
              require _value
              require (0 / _value) + stor1 >= stor1
              require (0 / _value) + stor1
              require ext_code.size(stor3)
              call stor3.transferFrom(address sender, address recipient, uint256 amount) with:
                   gas gas_remaining wei
                  args address(_from), this.address, _value
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              call _from with:
                 value eth.balance(this.address) * stor0 / (0 / _value) + stor1 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log SoldToken(
                    uint256 tokens=_value,
                    uint256 eth=eth.balance(this.address) * stor0 / (0 / _value) + stor1,
                    address to=_from)
          else:
              require _value * stor1 / stor1 == _value
              require _value * stor1 >= 0
              require _value
              require (_value * stor1 / _value) + stor1 >= stor1
              require (_value * stor1 / _value) + stor1
              require ext_code.size(stor3)
              call stor3.transferFrom(address sender, address recipient, uint256 amount) with:
                   gas gas_remaining wei
                  args address(_from), this.address, _value
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              call _from with:
                 value eth.balance(this.address) * stor0 / (_value * stor1 / _value) + stor1 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log SoldToken(
                    uint256 tokens=_value,
                    uint256 eth=eth.balance(this.address) * stor0 / (_value * stor1 / _value) + stor1,
                    address to=_from)
      else:
          require ext_call.return_data[0] * stor0 / stor0 == ext_call.return_data[0]
          if not stor1:
              require ext_call.return_data[0] * stor0 >= ext_call.return_data[0] * stor0
              require _value
              require (ext_call.return_data[0] * stor0 / _value) + stor1 >= stor1
              require (ext_call.return_data[0] * stor0 / _value) + stor1
              require ext_code.size(stor3)
              call stor3.transferFrom(address sender, address recipient, uint256 amount) with:
                   gas gas_remaining wei
                  args address(_from), this.address, _value
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              call _from with:
                 value eth.balance(this.address) * stor0 / (ext_call.return_data[0] * stor0 / _value) + stor1 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log SoldToken(
                    uint256 tokens=_value,
                    uint256 eth=eth.balance(this.address) * stor0 / (ext_call.return_data[0] * stor0 / _value) + stor1,
                    address to=_from)
          else:
              require _value * stor1 / stor1 == _value
              require (_value * stor1) + (ext_call.return_data[0] * stor0) >= ext_call.return_data[0] * stor0
              require _value
              require ((_value * stor1) + (ext_call.return_data[0] * stor0) / _value) + stor1 >= stor1
              require ((_value * stor1) + (ext_call.return_data[0] * stor0) / _value) + stor1
              require ext_code.size(stor3)
              call stor3.transferFrom(address sender, address recipient, uint256 amount) with:
                   gas gas_remaining wei
                  args address(_from), this.address, _value
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              require return_data.size >= 32
              call _from with:
                 value eth.balance(this.address) * stor0 / ((_value * stor1) + (ext_call.return_data[0] * stor0) / _value) + stor1 wei
                   gas 2300 * is_zero(value) wei
              if not ext_call.success:
                  revert with ext_call.return_data[0 len return_data.size]
              log SoldToken(
                    uint256 tokens=_value,
                    uint256 eth=eth.balance(this.address) * stor0 / ((_value * stor1) + (ext_call.return_data[0] * stor0) / _value) + stor1,
                    address to=_from)


