# Palkeoramix decompiler. 

const rateCent = 2 * 10^15
const ICOTokenHardCap = 1540000 * 10^18
const preICOTokenHardCap = 440000 * 10^18

def storage:
  stor0 is uint8 at storage 0
  stor0 is uint8 at storage 0 offset 160
  state is uint8 at storage 0 offset 168
  stor0 is uint128 at storage 0 offset 160
  owner is address at storage 0
  stor1 is mapping of uint256 at storage 1
  stor2 is mapping of uint256 at storage 2
  tokenAddress is address at storage 3
  startICO is uint256 at storage 4
  startPreICO is uint256 at storage 5
  period is uint256 at storage 6
  collectedCent is uint256 at storage 7
  stor8 is uint256 at storage 8
  soldTokens is uint256 at storage 9
  priceUSD is uint256 at storage 10
  stor11 is address at storage 11
  oracleAddress is address at storage 12

def soldTokens(): # not payable
  return soldTokens

def oracle(): # not payable
  return oracleAddress

def startICO(): # not payable
  return startICO

def owner(): # not payable
  return owner

def priceUSD(): # not payable
  return priceUSD

def collectedCent(): # not payable
  return collectedCent

def startPreICO(): # not payable
  return startPreICO

def state(): # not payable
  require state <= 7
  return state

def period(): # not payable
  return period

def token(): # not payable
  return tokenAddress

#
#  Regular functions
#

def changeOracle(address _oracle): # not payable
  require caller == owner
  require _oracle
  oracleAddress = _oracle

def transferOwnership(address newOwner): # not payable
  require caller == owner
  require newOwner
  owner = newOwner

def setPriceUSD(uint256 _priceUSDCents): # not payable
  if oracleAddress != caller:
      require caller == owner
  priceUSD = _priceUSDCents

def finishMinting(): # not payable
  require caller == owner
  require ext_code.size(tokenAddress)
  call tokenAddress.finishMinting() with:
       gas gas_remaining - 710 wei
  require ext_call.success

def pauseSale(): # not payable
  require caller == owner
  require state <= 7
  require state == 4
  state = 5
  require state <= 7
  log StateChanged(
        uint8 oldState=uint8(stor0.field_0),
        uint8 newState=5)

def pausePreSale(): # not payable
  require caller == owner
  require state <= 7
  require state == 1
  state = 2
  require state <= 7
  log StateChanged(
        uint8 oldState=uint8(stor0.field_0),
        uint8 newState=2)

def startCompanySell(): # not payable
  require caller == owner
  require state <= 7
  require state == 6
  state = 7
  require state <= 7
  log StateChanged(
        uint8 oldState=uint8(stor0.field_0),
        uint8 newState=7)

def finishICO(): # not payable
  require caller == owner
  require state <= 7
  require state == 4
  state = 6
  require state <= 7
  log StateChanged(
        uint8 oldState=uint8(stor0.field_0),
        uint8 newState=6)
  call stor11 with:
     value eth.balance(this.address) wei
       gas 3 * 10^6 wei
  require ext_call.success

def finishPreIco(): # not payable
  require caller == owner
  require state <= 7
  require state == 1
  state = 3
  require state <= 7
  log StateChanged(
        uint8 oldState=uint8(stor0.field_0),
        uint8 newState=3)
  call stor11 with:
     value eth.balance(this.address) wei
       gas 3 * 10^6 wei
  require ext_call.success

def startPreIco(uint256 _period, uint256 _priceUSD): # not payable
  require caller == owner
  require _period > 0
  require state <= 7
  if state:
      require state <= 7
      require state == 2
  priceUSD = _priceUSD
  startPreICO = block.timestamp
  period = _period * stor8
  state = 1
  require state <= 7
  log StateChanged(
        uint8 oldState=uint8(stor0.field_0),
        uint8 newState=1)

def startIco(uint256 _period, uint256 _priceUSD): # not payable
  require caller == owner
  require _period > 0
  require state <= 7
  if state != 1:
      require state <= 7
      if state != 5:
          require state <= 7
          require state == 3
  priceUSD = _priceUSD
  startICO = block.timestamp
  period = _period * stor8
  state = 4
  require state <= 7
  log StateChanged(
        uint8 oldState=uint8(stor0.field_0),
        uint8 newState=4)

def usdSale(address _to, uint256 _valueUSD): # not payable
  require caller == owner
  require 2 * 10^17 * _valueUSD / 2 * 10^15 == 100 * _valueUSD
  collectedCent += 100 * _valueUSD
  require ext_code.size(tokenAddress)
  call tokenAddress.mint(address _to, uint256 _amount) with:
       gas gas_remaining - 710 wei
      args address(_to), 2 * 10^17 * _valueUSD
  require ext_call.success
  require state <= 7
  if state == 4:
      stor2[address(_to)] += 2 * 10^17 * _valueUSD
  else:
      require state <= 7
      if state != 3:
          stor1[address(_to)] += 2 * 10^17 * _valueUSD
      else:
          stor2[address(_to)] += 2 * 10^17 * _valueUSD
  soldTokens += 2 * 10^17 * _valueUSD

def getDouble(): # not payable
  require not uint8(stor0.field_160)
  Mask(96, 0, stor0.field_160) = 1
  require state <= 7
  require state <= 7
  if state != 4:
      require state == 7
  if state == 4:
      stor1[caller] = 0
      require ext_code.size(tokenAddress)
      call tokenAddress.mint(address _to, uint256 _amount) with:
           gas gas_remaining - 710 wei
          args caller, stor1[caller]
      require ext_call.success
      stor2[caller] += stor1[caller]
  else:
      require state <= 7
      if state == 7:
          stor1[caller] = 0
          stor2[caller] = 0
          require ext_code.size(tokenAddress)
          call tokenAddress.mint(address _to, uint256 _amount) with:
               gas gas_remaining - 710 wei
              args caller, stor1[caller] + stor2[caller]
          require ext_call.success
  Mask(96, 0, stor0.field_160) = 0

def mintTokens() payable: 
  require state <= 7
  if state != 1:
      require state <= 7
      require state == 4
  if block.timestamp >= startICO + period:
      require block.timestamp < startPreICO + period
  require state <= 7
  if state == 1:
      require soldTokens < 440000 * 10^18
  else:
      require state <= 7
      if state != 4:
          require soldTokens < 0
      else:
          require soldTokens < 1540000 * 10^18
  require not uint8(stor0.field_160)
  Mask(96, 0, stor0.field_160) = 1
  require priceUSD
  require 2 * 10^15 * call.value / priceUSD / 2 * 10^15 == call.value / priceUSD
  require state <= 7
  if state == 1:
      if soldTokens + (2 * 10^15 * call.value / priceUSD) <= 440000 * 10^18:
          require ext_code.size(tokenAddress)
          call tokenAddress.mint(address _to, uint256 _amount) with:
               gas gas_remaining - 710 wei
              args caller, 2 * 10^15 * call.value / priceUSD
          require ext_call.success
          collectedCent += call.value / priceUSD
          soldTokens += 2 * 10^15 * call.value / priceUSD
          require state <= 7
          if state != 1:
              stor2[caller] += 2 * 10^15 * call.value / priceUSD
          else:
              stor1[caller] += 2 * 10^15 * call.value / priceUSD
      else:
          require soldTokens <= 440000 * 10^18
          if -soldTokens + 440000 * 10^18 / 2 * 10^15:
              require -soldTokens + 440000 * 10^18 / 2 * 10^15
              require -soldTokens + 440000 * 10^18 / 2 * 10^15 * priceUSD / -soldTokens + 440000 * 10^18 / 2 * 10^15 == priceUSD
          call caller with:
             value call.value - (-soldTokens + 440000 * 10^18 / 2 * 10^15 * priceUSD) wei
               gas 3 * 10^6 wei
          require ext_call.success
          require ext_code.size(tokenAddress)
          call tokenAddress.mint(address _to, uint256 _amount) with:
               gas gas_remaining - 710 wei
              args caller, -soldTokens + 440000 * 10^18
          require ext_call.success
          collectedCent += -soldTokens + 440000 * 10^18 / 2 * 10^15
          soldTokens = 440000 * 10^18
          require state <= 7
          if state != 1:
              stor2[caller] = stor2[caller] + -soldTokens + 440000 * 10^18
          else:
              stor1[caller] = stor1[caller] + -soldTokens + 440000 * 10^18
  else:
      require state <= 7
      if state != 4:
          if soldTokens + (2 * 10^15 * call.value / priceUSD) <= 0:
              require ext_code.size(tokenAddress)
              call tokenAddress.mint(address _to, uint256 _amount) with:
                   gas gas_remaining - 710 wei
                  args caller, 2 * 10^15 * call.value / priceUSD
              require ext_call.success
              collectedCent += call.value / priceUSD
              soldTokens += 2 * 10^15 * call.value / priceUSD
              require state <= 7
              if state != 1:
                  stor2[caller] += 2 * 10^15 * call.value / priceUSD
              else:
                  stor1[caller] += 2 * 10^15 * call.value / priceUSD
          else:
              require soldTokens <= 0
              if -soldTokens / 2 * 10^15:
                  require -soldTokens / 2 * 10^15
                  require -soldTokens / 2 * 10^15 * priceUSD / -soldTokens / 2 * 10^15 == priceUSD
              call caller with:
                 value call.value - (-soldTokens / 2 * 10^15 * priceUSD) wei
                   gas 3 * 10^6 wei
              require ext_call.success
              require ext_code.size(tokenAddress)
              call tokenAddress.mint(address _to, uint256 _amount) with:
                   gas gas_remaining - 710 wei
                  args caller, -soldTokens
              require ext_call.success
              collectedCent += -soldTokens / 2 * 10^15
              soldTokens = 0
              require state <= 7
              if state != 1:
                  stor2[caller] -= soldTokens
              else:
                  stor1[caller] -= soldTokens
      else:
          if soldTokens + (2 * 10^15 * call.value / priceUSD) <= 1540000 * 10^18:
              require ext_code.size(tokenAddress)
              call tokenAddress.mint(address _to, uint256 _amount) with:
                   gas gas_remaining - 710 wei
                  args caller, 2 * 10^15 * call.value / priceUSD
              require ext_call.success
              collectedCent += call.value / priceUSD
              soldTokens += 2 * 10^15 * call.value / priceUSD
              require state <= 7
              if state != 1:
                  stor2[caller] += 2 * 10^15 * call.value / priceUSD
              else:
                  stor1[caller] += 2 * 10^15 * call.value / priceUSD
          else:
              require soldTokens <= 1540000 * 10^18
              if -soldTokens + 1540000 * 10^18 / 2 * 10^15:
                  require -soldTokens + 1540000 * 10^18 / 2 * 10^15
                  require -soldTokens + 1540000 * 10^18 / 2 * 10^15 * priceUSD / -soldTokens + 1540000 * 10^18 / 2 * 10^15 == priceUSD
              call caller with:
                 value call.value - (-soldTokens + 1540000 * 10^18 / 2 * 10^15 * priceUSD) wei
                   gas 3 * 10^6 wei
              require ext_call.success
              require ext_code.size(tokenAddress)
              call tokenAddress.mint(address _to, uint256 _amount) with:
                   gas gas_remaining - 710 wei
                  args caller, -soldTokens + 1540000 * 10^18
              require ext_call.success
              collectedCent += -soldTokens + 1540000 * 10^18 / 2 * 10^15
              soldTokens = 1540000 * 10^18
              require state <= 7
              if state != 1:
                  stor2[caller] = stor2[caller] + -soldTokens + 1540000 * 10^18
              else:
                  stor1[caller] = stor1[caller] + -soldTokens + 1540000 * 10^18
  Mask(96, 0, stor0.field_160) = 0

def _fallback(?) payable: # default function
  require state <= 7
  if state != 1:
      require state <= 7
      require state == 4
  if block.timestamp >= startICO + period:
      require block.timestamp < startPreICO + period
  require state <= 7
  if state == 1:
      require soldTokens < 440000 * 10^18
  else:
      require state <= 7
      if state != 4:
          require soldTokens < 0
      else:
          require soldTokens < 1540000 * 10^18
  require not uint8(stor0.field_160)
  Mask(96, 0, stor0.field_160) = 1
  require priceUSD
  require 2 * 10^15 * call.value / priceUSD / 2 * 10^15 == call.value / priceUSD
  require state <= 7
  if state == 1:
      if soldTokens + (2 * 10^15 * call.value / priceUSD) <= 440000 * 10^18:
          require ext_code.size(tokenAddress)
          call tokenAddress.mint(address _to, uint256 _amount) with:
               gas gas_remaining - 710 wei
              args caller, 2 * 10^15 * call.value / priceUSD
          require ext_call.success
          collectedCent += call.value / priceUSD
          soldTokens += 2 * 10^15 * call.value / priceUSD
          require state <= 7
          if state != 1:
              stor2[caller] += 2 * 10^15 * call.value / priceUSD
          else:
              stor1[caller] += 2 * 10^15 * call.value / priceUSD
      else:
          require soldTokens <= 440000 * 10^18
          if -soldTokens + 440000 * 10^18 / 2 * 10^15:
              require -soldTokens + 440000 * 10^18 / 2 * 10^15
              require -soldTokens + 440000 * 10^18 / 2 * 10^15 * priceUSD / -soldTokens + 440000 * 10^18 / 2 * 10^15 == priceUSD
          call caller with:
             value call.value - (-soldTokens + 440000 * 10^18 / 2 * 10^15 * priceUSD) wei
               gas 3 * 10^6 wei
          require ext_call.success
          require ext_code.size(tokenAddress)
          call tokenAddress.mint(address _to, uint256 _amount) with:
               gas gas_remaining - 710 wei
              args caller, -soldTokens + 440000 * 10^18
          require ext_call.success
          collectedCent += -soldTokens + 440000 * 10^18 / 2 * 10^15
          soldTokens = 440000 * 10^18
          require state <= 7
          if state != 1:
              stor2[caller] = stor2[caller] + -soldTokens + 440000 * 10^18
          else:
              stor1[caller] = stor1[caller] + -soldTokens + 440000 * 10^18
  else:
      require state <= 7
      if state != 4:
          if soldTokens + (2 * 10^15 * call.value / priceUSD) <= 0:
              require ext_code.size(tokenAddress)
              call tokenAddress.mint(address _to, uint256 _amount) with:
                   gas gas_remaining - 710 wei
                  args caller, 2 * 10^15 * call.value / priceUSD
              require ext_call.success
              collectedCent += call.value / priceUSD
              soldTokens += 2 * 10^15 * call.value / priceUSD
              require state <= 7
              if state != 1:
                  stor2[caller] += 2 * 10^15 * call.value / priceUSD
              else:
                  stor1[caller] += 2 * 10^15 * call.value / priceUSD
          else:
              require soldTokens <= 0
              if -soldTokens / 2 * 10^15:
                  require -soldTokens / 2 * 10^15
                  require -soldTokens / 2 * 10^15 * priceUSD / -soldTokens / 2 * 10^15 == priceUSD
              call caller with:
                 value call.value - (-soldTokens / 2 * 10^15 * priceUSD) wei
                   gas 3 * 10^6 wei
              require ext_call.success
              require ext_code.size(tokenAddress)
              call tokenAddress.mint(address _to, uint256 _amount) with:
                   gas gas_remaining - 710 wei
                  args caller, -soldTokens
              require ext_call.success
              collectedCent += -soldTokens / 2 * 10^15
              soldTokens = 0
              require state <= 7
              if state != 1:
                  stor2[caller] -= soldTokens
              else:
                  stor1[caller] -= soldTokens
      else:
          if soldTokens + (2 * 10^15 * call.value / priceUSD) <= 1540000 * 10^18:
              require ext_code.size(tokenAddress)
              call tokenAddress.mint(address _to, uint256 _amount) with:
                   gas gas_remaining - 710 wei
                  args caller, 2 * 10^15 * call.value / priceUSD
              require ext_call.success
              collectedCent += call.value / priceUSD
              soldTokens += 2 * 10^15 * call.value / priceUSD
              require state <= 7
              if state != 1:
                  stor2[caller] += 2 * 10^15 * call.value / priceUSD
              else:
                  stor1[caller] += 2 * 10^15 * call.value / priceUSD
          else:
              require soldTokens <= 1540000 * 10^18
              if -soldTokens + 1540000 * 10^18 / 2 * 10^15:
                  require -soldTokens + 1540000 * 10^18 / 2 * 10^15
                  require -soldTokens + 1540000 * 10^18 / 2 * 10^15 * priceUSD / -soldTokens + 1540000 * 10^18 / 2 * 10^15 == priceUSD
              call caller with:
                 value call.value - (-soldTokens + 1540000 * 10^18 / 2 * 10^15 * priceUSD) wei
                   gas 3 * 10^6 wei
              require ext_call.success
              require ext_code.size(tokenAddress)
              call tokenAddress.mint(address _to, uint256 _amount) with:
                   gas gas_remaining - 710 wei
                  args caller, -soldTokens + 1540000 * 10^18
              require ext_call.success
              collectedCent += -soldTokens + 1540000 * 10^18 / 2 * 10^15
              soldTokens = 1540000 * 10^18
              require state <= 7
              if state != 1:
                  stor2[caller] = stor2[caller] + -soldTokens + 1540000 * 10^18
              else:
                  stor1[caller] = stor1[caller] + -soldTokens + 1540000 * 10^18
  Mask(96, 0, stor0.field_160) = 0


