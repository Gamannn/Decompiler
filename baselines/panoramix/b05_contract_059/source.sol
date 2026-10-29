# Palkeoramix decompiler. 

def storage:
  name is array of uint256 at storage 0
  symbol is array of uint256 at storage 1
  decimals is uint8 at storage 2
  _totalSupply is uint256 at storage 3
  stor4 is uint256 at storage 4
  stor5 is uint256 at storage 5
  stor6 is uint256 at storage 6
  stor7 is uint256 at storage 7
  stor8 is mapping of address at storage 8
  stor9 is mapping of uint256 at storage 9
  stor10 is mapping of uint256 at storage 10
  stor11 is uint256 at storage 11
  stor12 is uint256 at storage 12
  stor13 is uint8 at storage 13
  balanceOf is mapping of uint256 at storage 14
  allowance is mapping of uint256 at storage 15
  owner is address at storage 16

def name(): # not payable
  return name[0 len name.length]

def totalSupply(): # not payable
  return _totalSupply

def decimals(): # not payable
  return decimals

def _totalSupply(): # not payable
  return _totalSupply

def balanceOf(address account): # not payable
  return balanceOf[address(account)]

def owner(): # not payable
  return owner

def symbol(): # not payable
  return symbol[0 len symbol.length]

def allowance(address owner, address spender): # not payable
  return allowance[address(owner)][address(spender)]

#
#  Regular functions
#

def drain(): # not payable
  require owner == caller
  call owner with:
     value eth.balance(this.address) wei
       gas 2300 * is_zero(value) wei

def startICO(): # not payable
  require owner == caller
  stor6 = block.timestamp
  stor7 = block.timestamp + (744 * 24 * 3600)
  stor4 = 0
  stor5 = 0

def transferOwnership(address newOwner): # not payable
  require owner == caller
  balanceOf[newOwner] = balanceOf[stor16]
  balanceOf[stor16] = 0
  owner = newOwner

def endICO(): # not payable
  require owner == caller
  stor13 = 1
  if balanceOf[stor16] > 13 * 10^13:
      _totalSupply = _totalSupply + -balanceOf[stor16] + 13 * 10^13
      balanceOf[stor16] = 13 * 10^13

def approve(address spender, uint256 amount): # not payable
  allowance[caller][address(spender)] = amount
  log Approval(
        address owner=amount,
        address spender=caller,
        uint256 value=spender)
  return 1

def transferFrom(address sender, address recipient, uint256 amount): # not payable
  if amount <= 0:
      return 0
  require amount + balanceOf[address(recipient)] >= balanceOf[address(recipient)]
  require amount + balanceOf[address(recipient)] >= amount
  balanceOf[address(recipient)] += amount
  require amount <= balanceOf[sender]
  balanceOf[address(sender)] = balanceOf[sender] - amount
  require amount <= allowance[address(sender)][caller]
  allowance[address(sender)][caller] -= amount
  log Transfer(
        address from=amount,
        address to=sender,
        uint256 value=recipient)
  return 1

def _fallback(?) payable: # default function
  if stor13:
      require owner == caller
      stor12 = call.value
  else:
      if owner == caller:
          stor12 = call.value
      else:
          if block.timestamp < stor4:
              if block.timestamp >= stor6:
                  if block.timestamp < stor7:
                      if block.timestamp >= stor6:
                          if block.timestamp <= stor6 + (168 * 24 * 3600):
                              stor11++
                              stor8[stor11 + 1] = caller
                              stor9[stor11] = call.value
                              stor10[stor11] = 250 * call.value / 10^10
                              balanceOf[stor16] -= stor10[stor11]
                              balanceOf[stor8[stor11]] += stor10[stor11]
                              log ico(
                                    uint256 counter=stor11,
                                    address investors=stor8[stor11],
                                    uint256 weiReceived=stor9[stor11],
                                    uint256 boptsent=stor10[stor11])
                          else:
                              if block.timestamp >= stor6 + (168 * 24 * 3600):
                                  if block.timestamp <= stor6 + (336 * 24 * 3600):
                                      stor11++
                                      stor8[stor11 + 1] = caller
                                      stor9[stor11] = call.value
                                      stor10[stor11] = 220 * call.value / 10^10
                                      balanceOf[stor16] -= stor10[stor11]
                                      balanceOf[stor8[stor11]] += stor10[stor11]
                                      log ico(
                                            uint256 counter=stor11,
                                            address investors=stor8[stor11],
                                            uint256 weiReceived=stor9[stor11],
                                            uint256 boptsent=stor10[stor11])
                                  else:
                                      if block.timestamp >= stor6 + (336 * 24 * 3600):
                                          if block.timestamp <= stor6 + (744 * 24 * 3600):
                                              stor11++
                                              stor8[stor11 + 1] = caller
                                              stor9[stor11] = call.value
                                              stor10[stor11] = 200 * call.value / 10^10
                                              balanceOf[stor16] -= stor10[stor11]
                                              balanceOf[stor8[stor11]] += stor10[stor11]
                                              log ico(
                                                    uint256 counter=stor11,
                                                    address investors=stor8[stor11],
                                                    uint256 weiReceived=stor9[stor11],
                                                    uint256 boptsent=stor10[stor11])
          else:
              if block.timestamp <= stor5:
                  if balanceOf[stor16] - (400 * call.value / 10^10) >= 19 * 10^14:
                      stor11++
                      stor8[stor11 + 1] = caller
                      stor9[stor11] = call.value
                      stor10[stor11] = 400 * call.value / 10^10
                      balanceOf[stor16] -= stor10[stor11]
                      balanceOf[stor8[stor11]] += stor10[stor11]
                      log preico(
                            uint256 counter=stor11,
                            address investors=stor8[stor11],
                            uint256 weiReceived=stor9[stor11],
                            uint256 boptsent=stor10[stor11])
              else:
                  if block.timestamp >= stor6:
                      if block.timestamp < stor7:
                          if block.timestamp >= stor6:
                              if block.timestamp <= stor6 + (168 * 24 * 3600):
                                  stor11++
                                  stor8[stor11 + 1] = caller
                                  stor9[stor11] = call.value
                                  stor10[stor11] = 250 * call.value / 10^10
                                  balanceOf[stor16] -= stor10[stor11]
                                  balanceOf[stor8[stor11]] += stor10[stor11]
                                  log ico(
                                        uint256 counter=stor11,
                                        address investors=stor8[stor11],
                                        uint256 weiReceived=stor9[stor11],
                                        uint256 boptsent=stor10[stor11])
                              else:
                                  if block.timestamp >= stor6 + (168 * 24 * 3600):
                                      if block.timestamp <= stor6 + (336 * 24 * 3600):
                                          stor11++
                                          stor8[stor11 + 1] = caller
                                          stor9[stor11] = call.value
                                          stor10[stor11] = 220 * call.value / 10^10
                                          balanceOf[stor16] -= stor10[stor11]
                                          balanceOf[stor8[stor11]] += stor10[stor11]
                                          log ico(
                                                uint256 counter=stor11,
                                                address investors=stor8[stor11],
                                                uint256 weiReceived=stor9[stor11],
                                                uint256 boptsent=stor10[stor11])
                                      else:
                                          if block.timestamp >= stor6 + (336 * 24 * 3600):
                                              if block.timestamp <= stor6 + (744 * 24 * 3600):
                                                  stor11++
                                                  stor8[stor11 + 1] = caller
                                                  stor9[stor11] = call.value
                                                  stor10[stor11] = 200 * call.value / 10^10
                                                  balanceOf[stor16] -= stor10[stor11]
                                                  balanceOf[stor8[stor11]] += stor10[stor11]
                                                  log ico(
                                                        uint256 counter=stor11,
                                                        address investors=stor8[stor11],
                                                        uint256 weiReceived=stor9[stor11],
                                                        uint256 boptsent=stor10[stor11])

def transfer(address recipient, uint256 amount): # not payable
  if owner != caller:
      if owner != caller:
          if amount <= 0:
              return 0
          require amount <= balanceOf[caller]
          balanceOf[caller] -= amount
          require amount + balanceOf[recipient] >= balanceOf[recipient]
      else:
          if block.timestamp < stor5:
              if owner != caller:
                  if amount <= 0:
                      return 0
                  require amount <= balanceOf[caller]
                  balanceOf[caller] -= amount
              else:
                  if balanceOf[stor16] - amount >= 13 * 10^13:
                      if owner != caller:
                          if amount <= 0:
                              return 0
                          require amount <= balanceOf[caller]
                          balanceOf[caller] -= amount
                      else:
                          if balanceOf[stor16] - amount >= 975 * 10^11:
                              if owner != caller:
                                  if amount <= 0:
                                      return 0
                                  require amount <= balanceOf[caller]
                                  balanceOf[caller] -= amount
                              else:
                                  if balanceOf[stor16] - amount >= 43 * 10^12:
                                      if amount <= 0:
                                          return 0
                                      require amount <= balanceOf[caller]
                                      balanceOf[caller] -= amount
                                  else:
                                      if block.timestamp < stor6 + (12960 * 24 * 3600):
                                          return 0
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                          else:
                              if block.timestamp < stor6 + (8640 * 24 * 3600):
                                  return 0
                              if owner != caller:
                                  if amount <= 0:
                                      return 0
                                  require amount <= balanceOf[caller]
                                  balanceOf[caller] -= amount
                              else:
                                  if balanceOf[stor16] - amount >= 43 * 10^12:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
                  else:
                      if block.timestamp < stor6 + (4320 * 24 * 3600):
                          return 0
                      if owner != caller:
                          if amount <= 0:
                              return 0
                          require amount <= balanceOf[caller]
                          balanceOf[caller] -= amount
                      else:
                          if balanceOf[stor16] - amount >= 975 * 10^11:
                              if owner != caller:
                                  if amount <= 0:
                                      return 0
                                  require amount <= balanceOf[caller]
                                  balanceOf[caller] -= amount
                              else:
                                  if balanceOf[stor16] - amount >= 43 * 10^12:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
                          else:
                              if block.timestamp < stor6 + (8640 * 24 * 3600):
                                  return 0
                              if owner != caller:
                                  if amount > 0:
                                      require amount <= balanceOf[caller]
                              else:
                                  if balanceOf[stor16] - amount >= 43 * 10^12:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
          else:
              if block.timestamp > stor5 + (384 * 24 * 3600):
                  if owner != caller:
                      if amount <= 0:
                          return 0
                      require amount <= balanceOf[caller]
                      balanceOf[caller] -= amount
                  else:
                      if balanceOf[stor16] - amount >= 13 * 10^13:
                          if owner != caller:
                              if amount <= 0:
                                  return 0
                              require amount <= balanceOf[caller]
                              balanceOf[caller] -= amount
                          else:
                              if balanceOf[stor16] - amount >= 975 * 10^11:
                                  if owner != caller:
                                      if amount <= 0:
                                          return 0
                                      require amount <= balanceOf[caller]
                                      balanceOf[caller] -= amount
                                  else:
                                      if balanceOf[stor16] - amount >= 43 * 10^12:
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
                                      else:
                                          if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                              else:
                                  if block.timestamp < stor6 + (8640 * 24 * 3600):
                                      return 0
                                  if owner != caller:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if balanceOf[stor16] - amount >= 43 * 10^12:
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
                                      else:
                                          if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                      else:
                          if block.timestamp < stor6 + (4320 * 24 * 3600):
                              return 0
                          if owner != caller:
                              if amount <= 0:
                                  return 0
                              require amount <= balanceOf[caller]
                              balanceOf[caller] -= amount
                          else:
                              if balanceOf[stor16] - amount < 975 * 10^11:
                                  if block.timestamp < stor6 + (8640 * 24 * 3600):
                                      return 0
                              if owner != caller:
                                  if amount > 0:
                                      require amount <= balanceOf[caller]
                              else:
                                  if balanceOf[stor16] - amount >= 43 * 10^12:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
              else:
                  if balanceOf[stor16] - amount < 185 * 10^13:
                      return 0
                  if owner != caller:
                      if amount <= 0:
                          return 0
                      require amount <= balanceOf[caller]
                      balanceOf[caller] -= amount
                  else:
                      if balanceOf[stor16] - amount >= 13 * 10^13:
                          if owner != caller:
                              if amount <= 0:
                                  return 0
                              require amount <= balanceOf[caller]
                              balanceOf[caller] -= amount
                          else:
                              if balanceOf[stor16] - amount < 975 * 10^11:
                                  if block.timestamp < stor6 + (8640 * 24 * 3600):
                                      return 0
                              if owner != caller:
                                  if amount > 0:
                                      require amount <= balanceOf[caller]
                              else:
                                  if balanceOf[stor16] - amount >= 43 * 10^12:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
                      else:
                          if block.timestamp < stor6 + (4320 * 24 * 3600):
                              return 0
                          if owner != caller:
                              if amount > 0:
                                  require amount <= balanceOf[caller]
                          else:
                              if balanceOf[stor16] - amount < 975 * 10^11:
                                  if block.timestamp < stor6 + (8640 * 24 * 3600):
                                      return 0
                              if owner != caller:
                                  if amount > 0:
                                      require amount <= balanceOf[caller]
                              else:
                                  if balanceOf[stor16] - amount >= 43 * 10^12:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
  else:
      if block.timestamp < stor4:
          if owner != caller:
              if amount <= 0:
                  return 0
              require amount <= balanceOf[caller]
              balanceOf[caller] -= amount
          else:
              if block.timestamp < stor5:
                  if owner != caller:
                      if amount <= 0:
                          return 0
                      require amount <= balanceOf[caller]
                      balanceOf[caller] -= amount
                  else:
                      if balanceOf[stor16] - amount >= 13 * 10^13:
                          if owner != caller:
                              if amount <= 0:
                                  return 0
                              require amount <= balanceOf[caller]
                              balanceOf[caller] -= amount
                          else:
                              if balanceOf[stor16] - amount >= 975 * 10^11:
                                  if owner != caller:
                                      if amount <= 0:
                                          return 0
                                      require amount <= balanceOf[caller]
                                      balanceOf[caller] -= amount
                                  else:
                                      if balanceOf[stor16] - amount >= 43 * 10^12:
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
                                      else:
                                          if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                              else:
                                  if block.timestamp < stor6 + (8640 * 24 * 3600):
                                      return 0
                                  if owner != caller:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if balanceOf[stor16] - amount >= 43 * 10^12:
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
                                      else:
                                          if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                      else:
                          if block.timestamp < stor6 + (4320 * 24 * 3600):
                              return 0
                          if owner != caller:
                              if amount <= 0:
                                  return 0
                              require amount <= balanceOf[caller]
                              balanceOf[caller] -= amount
                          else:
                              if balanceOf[stor16] - amount < 975 * 10^11:
                                  if block.timestamp < stor6 + (8640 * 24 * 3600):
                                      return 0
                              if owner != caller:
                                  if amount > 0:
                                      require amount <= balanceOf[caller]
                              else:
                                  if balanceOf[stor16] - amount >= 43 * 10^12:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
              else:
                  if block.timestamp > stor5 + (384 * 24 * 3600):
                      if owner != caller:
                          if amount <= 0:
                              return 0
                          require amount <= balanceOf[caller]
                          balanceOf[caller] -= amount
                      else:
                          if balanceOf[stor16] - amount >= 13 * 10^13:
                              if owner != caller:
                                  if amount <= 0:
                                      return 0
                                  require amount <= balanceOf[caller]
                                  balanceOf[caller] -= amount
                              else:
                                  if balanceOf[stor16] - amount < 975 * 10^11:
                                      if block.timestamp < stor6 + (8640 * 24 * 3600):
                                          return 0
                                  if owner != caller:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if balanceOf[stor16] - amount >= 43 * 10^12:
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
                                      else:
                                          if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                          else:
                              if block.timestamp < stor6 + (4320 * 24 * 3600):
                                  return 0
                              if owner != caller:
                                  if amount > 0:
                                      require amount <= balanceOf[caller]
                              else:
                                  if balanceOf[stor16] - amount < 975 * 10^11:
                                      if block.timestamp < stor6 + (8640 * 24 * 3600):
                                          return 0
                                  if owner != caller:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if balanceOf[stor16] - amount >= 43 * 10^12:
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
                                      else:
                                          if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                  else:
                      if balanceOf[stor16] - amount < 185 * 10^13:
                          return 0
                      if owner != caller:
                          if amount <= 0:
                              return 0
                          require amount <= balanceOf[caller]
                          balanceOf[caller] -= amount
                      else:
                          if balanceOf[stor16] - amount >= 13 * 10^13:
                              if owner != caller:
                                  if amount > 0:
                                      require amount <= balanceOf[caller]
                              else:
                                  if balanceOf[stor16] - amount < 975 * 10^11:
                                      if block.timestamp < stor6 + (8640 * 24 * 3600):
                                          return 0
                                  if owner != caller:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if balanceOf[stor16] - amount >= 43 * 10^12:
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
                                      else:
                                          if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                          else:
                              if block.timestamp < stor6 + (4320 * 24 * 3600):
                                  return 0
                              if owner != caller:
                                  if amount > 0:
                                      require amount <= balanceOf[caller]
                              else:
                                  if balanceOf[stor16] - amount >= 975 * 10^11:
                                      if owner != caller:
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
                                      else:
                                          if balanceOf[stor16] - amount >= 43 * 10^12:
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                                          else:
                                              if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                                  if amount > 0:
                                                      require amount <= balanceOf[caller]
                                  else:
                                      if block.timestamp < stor6 + (8640 * 24 * 3600):
                                          return 0
                                      if owner != caller:
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
                                      else:
                                          if balanceOf[stor16] - amount >= 43 * 10^12:
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                                          else:
                                              if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                                  if amount > 0:
      else:
          if block.timestamp > stor5:
              if owner != caller:
                  if amount <= 0:
                      return 0
                  require amount <= balanceOf[caller]
                  balanceOf[caller] -= amount
              else:
                  if block.timestamp < stor5:
                      if owner != caller:
                          if amount <= 0:
                              return 0
                          require amount <= balanceOf[caller]
                          balanceOf[caller] -= amount
                      else:
                          if balanceOf[stor16] - amount >= 13 * 10^13:
                              if owner != caller:
                                  if amount <= 0:
                                      return 0
                                  require amount <= balanceOf[caller]
                                  balanceOf[caller] -= amount
                              else:
                                  if balanceOf[stor16] - amount < 975 * 10^11:
                                      if block.timestamp < stor6 + (8640 * 24 * 3600):
                                          return 0
                                  if owner != caller:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if balanceOf[stor16] - amount >= 43 * 10^12:
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
                                      else:
                                          if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                          else:
                              if block.timestamp < stor6 + (4320 * 24 * 3600):
                                  return 0
                              if owner != caller:
                                  if amount > 0:
                                      require amount <= balanceOf[caller]
                              else:
                                  if balanceOf[stor16] - amount < 975 * 10^11:
                                      if block.timestamp < stor6 + (8640 * 24 * 3600):
                                          return 0
                                  if owner != caller:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if balanceOf[stor16] - amount >= 43 * 10^12:
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
                                      else:
                                          if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                  else:
                      if block.timestamp > stor5 + (384 * 24 * 3600):
                          if owner != caller:
                              if amount <= 0:
                                  return 0
                              require amount <= balanceOf[caller]
                              balanceOf[caller] -= amount
                          else:
                              if balanceOf[stor16] - amount >= 13 * 10^13:
                                  if owner != caller:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if balanceOf[stor16] - amount < 975 * 10^11:
                                          if block.timestamp < stor6 + (8640 * 24 * 3600):
                                              return 0
                                      if owner != caller:
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
                                      else:
                                          if balanceOf[stor16] - amount >= 43 * 10^12:
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                                          else:
                                              if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                                  if amount > 0:
                                                      require amount <= balanceOf[caller]
                              else:
                                  if block.timestamp < stor6 + (4320 * 24 * 3600):
                                      return 0
                                  if owner != caller:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if balanceOf[stor16] - amount >= 975 * 10^11:
                                          if owner != caller:
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                                          else:
                                              if balanceOf[stor16] - amount >= 43 * 10^12:
                                                  if amount > 0:
                                                      require amount <= balanceOf[caller]
                                              else:
                                                  if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                                      if amount > 0:
                                                          require amount <= balanceOf[caller]
                                      else:
                                          if block.timestamp < stor6 + (8640 * 24 * 3600):
                                              return 0
                                          if owner != caller:
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                                          else:
                                              if balanceOf[stor16] - amount >= 43 * 10^12:
                                                  if amount > 0:
                                                      require amount <= balanceOf[caller]
                                              else:
                                                  if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                                      if amount > 0:
                      else:
                          if balanceOf[stor16] - amount < 185 * 10^13:
                              return 0
                          if owner != caller:
                              if amount > 0:
                                  require amount <= balanceOf[caller]
                          else:
                              if balanceOf[stor16] - amount >= 13 * 10^13:
                                  if owner != caller:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if balanceOf[stor16] - amount >= 975 * 10^11:
                                          if owner != caller:
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                                          else:
                                              if balanceOf[stor16] - amount >= 43 * 10^12:
                                                  if amount > 0:
                                                      require amount <= balanceOf[caller]
                                              else:
                                                  if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                                      if amount > 0:
                                                          require amount <= balanceOf[caller]
                                      else:
                                          if block.timestamp < stor6 + (8640 * 24 * 3600):
                                              return 0
                                          if owner != caller:
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                                          else:
                                              if balanceOf[stor16] - amount >= 43 * 10^12:
                                                  if amount > 0:
                                                      require amount <= balanceOf[caller]
                                              else:
                                                  if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                                      if amount > 0:
                              else:
                                  if block.timestamp < stor6 + (4320 * 24 * 3600):
                                      return 0
                                  if owner != caller:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if balanceOf[stor16] - amount >= 975 * 10^11:
                                          if owner != caller:
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                                          else:
                                              if balanceOf[stor16] - amount >= 43 * 10^12:
                                                  if amount > 0:
                                                      require amount <= balanceOf[caller]
                                              else:
                                                  if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                                      if amount > 0:
                                      else:
                                          if block.timestamp >= stor6 + (8640 * 24 * 3600):
                                              if owner != caller:
                                                  if amount > 0:
                                                      require amount <= balanceOf[caller]
                                              else:
                                                  if balanceOf[stor16] - amount >= 43 * 10^12:
                                                      if amount > 0:
                                                  else:
                                                      if block.timestamp >= stor6 + (12960 * 24 * 3600):
          else:
              if balanceOf[stor16] - amount < 19 * 10^14:
                  return 0
              if owner != caller:
                  if amount <= 0:
                      return 0
                  require amount <= balanceOf[caller]
                  balanceOf[caller] -= amount
              else:
                  if block.timestamp < stor5:
                      if owner != caller:
                          if amount <= 0:
                              return 0
                          require amount <= balanceOf[caller]
                          balanceOf[caller] -= amount
                      else:
                          if balanceOf[stor16] - amount >= 13 * 10^13:
                              if owner != caller:
                                  if amount > 0:
                                      require amount <= balanceOf[caller]
                              else:
                                  if balanceOf[stor16] - amount < 975 * 10^11:
                                      if block.timestamp < stor6 + (8640 * 24 * 3600):
                                          return 0
                                  if owner != caller:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if balanceOf[stor16] - amount >= 43 * 10^12:
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
                                      else:
                                          if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                          else:
                              if block.timestamp < stor6 + (4320 * 24 * 3600):
                                  return 0
                              if owner != caller:
                                  if amount > 0:
                                      require amount <= balanceOf[caller]
                              else:
                                  if balanceOf[stor16] - amount >= 975 * 10^11:
                                      if owner != caller:
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
                                      else:
                                          if balanceOf[stor16] - amount >= 43 * 10^12:
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                                          else:
                                              if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                                  if amount > 0:
                                                      require amount <= balanceOf[caller]
                                  else:
                                      if block.timestamp < stor6 + (8640 * 24 * 3600):
                                          return 0
                                      if owner != caller:
                                          if amount > 0:
                                              require amount <= balanceOf[caller]
                                      else:
                                          if balanceOf[stor16] - amount >= 43 * 10^12:
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                                          else:
                                              if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                                  if amount > 0:
                  else:
                      if block.timestamp > stor5 + (384 * 24 * 3600):
                          if owner != caller:
                              if amount > 0:
                                  require amount <= balanceOf[caller]
                          else:
                              if balanceOf[stor16] - amount >= 13 * 10^13:
                                  if owner != caller:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if balanceOf[stor16] - amount >= 975 * 10^11:
                                          if owner != caller:
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                                          else:
                                              if balanceOf[stor16] - amount >= 43 * 10^12:
                                                  if amount > 0:
                                                      require amount <= balanceOf[caller]
                                              else:
                                                  if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                                      if amount > 0:
                                                          require amount <= balanceOf[caller]
                                      else:
                                          if block.timestamp < stor6 + (8640 * 24 * 3600):
                                              return 0
                                          if owner != caller:
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                                          else:
                                              if balanceOf[stor16] - amount >= 43 * 10^12:
                                                  if amount > 0:
                                                      require amount <= balanceOf[caller]
                                              else:
                                                  if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                                      if amount > 0:
                              else:
                                  if block.timestamp < stor6 + (4320 * 24 * 3600):
                                      return 0
                                  if owner != caller:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if balanceOf[stor16] - amount >= 975 * 10^11:
                                          if owner != caller:
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                                          else:
                                              if balanceOf[stor16] - amount >= 43 * 10^12:
                                                  if amount > 0:
                                                      require amount <= balanceOf[caller]
                                              else:
                                                  if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                                      if amount > 0:
                                      else:
                                          if block.timestamp >= stor6 + (8640 * 24 * 3600):
                                              if owner != caller:
                                                  if amount > 0:
                                                      require amount <= balanceOf[caller]
                                              else:
                                                  if balanceOf[stor16] - amount >= 43 * 10^12:
                                                      if amount > 0:
                                                  else:
                                                      if block.timestamp >= stor6 + (12960 * 24 * 3600):
                      else:
                          if balanceOf[stor16] - amount < 185 * 10^13:
                              return 0
                          if owner != caller:
                              if amount > 0:
                                  require amount <= balanceOf[caller]
                          else:
                              if balanceOf[stor16] - amount >= 13 * 10^13:
                                  if owner != caller:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if balanceOf[stor16] - amount >= 975 * 10^11:
                                          if owner != caller:
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                                          else:
                                              if balanceOf[stor16] - amount >= 43 * 10^12:
                                                  if amount > 0:
                                                      require amount <= balanceOf[caller]
                                              else:
                                                  if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                                      if amount > 0:
                                      else:
                                          if block.timestamp >= stor6 + (8640 * 24 * 3600):
                                              if owner != caller:
                                                  if amount > 0:
                                                      require amount <= balanceOf[caller]
                                              else:
                                                  if balanceOf[stor16] - amount >= 43 * 10^12:
                                                      if amount > 0:
                                                  else:
                                                      if block.timestamp >= stor6 + (12960 * 24 * 3600):
                              else:
                                  if block.timestamp < stor6 + (4320 * 24 * 3600):
                                      return 0
                                  if owner != caller:
                                      if amount > 0:
                                          require amount <= balanceOf[caller]
                                  else:
                                      if balanceOf[stor16] - amount >= 975 * 10^11:
                                          if owner != caller:
                                              if amount > 0:
                                                  require amount <= balanceOf[caller]
                                          else:
                                              if balanceOf[stor16] - amount >= 43 * 10^12:
                                                  if amount > 0:
                                              else:
                                                  if block.timestamp >= stor6 + (12960 * 24 * 3600):
                                      else:
                                          if block.timestamp >= stor6 + (8640 * 24 * 3600):
                                              if owner != caller:
                                                  if amount > 0:
                                              else:
                                                  if balanceOf[stor16] - amount < 43 * 10^12:
                                                      if block.timestamp >= stor6 + (12960 * 24 * 3600):
  ...  # Decompilation aborted, sorry: ("decompilation didn't finish",)


