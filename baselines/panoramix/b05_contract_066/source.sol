# Palkeoramix decompiler. 

def storage:
  owner is address at storage 0
  tokenAddress is address at storage 1
  authorizeAddress is address at storage 2
  backEndOperatorAddress is address at storage 3
  stor4 is address at storage 4
  stor5 is mapping of uint8 at storage 5
  investedEther is mapping of uint256 at storage 6
  startPreICO is uint256 at storage 7
  endPreICO is uint256 at storage 8
  investors is uint256 at storage 9
  weisRaised is uint256 at storage 10
  hardCap1Stage is uint256 at storage 11
  buyPrice is uint256 at storage 12
  euroPrice is uint256 at storage 13
  soldTokens is uint256 at storage 14

def backEndOperator(): # not payable
  return backEndOperatorAddress

def investedEther(address _param1): # not payable
  return investedEther[_param1]

def soldTokens(): # not payable
  return soldTokens

def euroPrice(): # not payable
  return euroPrice

def endPreICO(): # not payable
  return endPreICO

def buyPrice(): # not payable
  return buyPrice

def investors(): # not payable
  return investors

def owner(): # not payable
  return owner

def whitelist(address _param1): # not payable
  return bool(stor5[_param1])

def authorize(): # not payable
  return authorizeAddress

def startPreICO(): # not payable
  return startPreICO

def hardCap1Stage(): # not payable
  return hardCap1Stage

def weisRaised(): # not payable
  return weisRaised

def token(): # not payable
  return tokenAddress

#
#  Regular functions
#

def setEndSale(uint256 newEndSale): # not payable
  require caller == owner
  endPreICO = newEndSale

def setStartSale(uint256 newStartSale): # not payable
  require caller == owner
  startPreICO = newStartSale

def setBackEndAddress(address newBackEndOperator): # not payable
  require caller == owner
  backEndOperatorAddress = newBackEndOperator

def isPreICO(): # not payable
  if block.timestamp < startPreICO:
      return block.timestamp >= startPreICO
  return block.timestamp <= endPreICO

def transferEthFromContract(address _to, uint256 amount): # not payable
  require caller == owner
  call _to with:
     value amount wei
       gas 2300 * is_zero(value) wei
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]

def setBuyPrice(uint256 newBuyPrice): # not payable
  if backEndOperatorAddress != caller:
      require caller == owner
  euroPrice = newBuyPrice
  require euroPrice
  buyPrice = 10^18 / euroPrice / 10
  log UpdateDollar(
        uint256 time=block.timestamp,
        uint256 _rate=euroPrice)

def _fallback(?) payable: # default function
  require ext_code.size(authorizeAddress)
  call authorizeAddress.isWhitelisted(address _user) with:
       gas gas_remaining wei
      args caller
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require ext_call.return_data[0]
  require block.timestamp >= startPreICO
  require block.timestamp <= endPreICO
  if not buyPrice:
      require call.value >= 0
  else:
      require buyPrice
      require 100 * buyPrice / buyPrice == 100
      require call.value >= 100 * buyPrice
  if not call.value:
      require buyPrice
      require ext_code.size(tokenAddress)
      call tokenAddress.mintFromICO(address _to, uint256 _amount) with:
           gas gas_remaining wei
          args caller, 0 / buyPrice
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require soldTokens + (0 / buyPrice) >= soldTokens
      soldTokens += 0 / buyPrice
      require ext_code.size(tokenAddress)
      call tokenAddress.mintFromICO(address _to, uint256 _amount) with:
           gas gas_remaining wei
          args stor4, 0 / buyPrice / 250
  else:
      require call.value
      require 10^18 * call.value / call.value == 10^18
      require buyPrice
      require ext_code.size(tokenAddress)
      call tokenAddress.mintFromICO(address _to, uint256 _amount) with:
           gas gas_remaining wei
          args caller, 10^18 * call.value / buyPrice
      if not ext_call.success:
          revert with ext_call.return_data[0 len return_data.size]
      require return_data.size >= 32
      require soldTokens + (10^18 * call.value / buyPrice) >= soldTokens
      soldTokens += 10^18 * call.value / buyPrice
      require ext_code.size(tokenAddress)
      call tokenAddress.mintFromICO(address _to, uint256 _amount) with:
           gas gas_remaining wei
          args stor4, 10^18 * call.value / buyPrice / 250
  if not ext_call.success:
      revert with ext_call.return_data[0 len return_data.size]
  require return_data.size >= 32
  require weisRaised + call.value >= weisRaised
  weisRaised += call.value
  require soldTokens <= hardCap1Stage
  require investedEther[caller] + call.value >= investedEther[caller]
  investedEther[caller] += call.value


